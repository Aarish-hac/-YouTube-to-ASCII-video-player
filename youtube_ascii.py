import os
import sys
import cv2
import numpy as np
import subprocess
import tempfile
import threading
import time

try:
    import yt_dlp
except ImportError:
    subprocess.check_call([sys.executable, "-m", "pip", "install", "yt-dlp", "opencv-python", "numpy", "pygame"])
    import yt_dlp

try:
    import pygame
except ImportError:
    subprocess.check_call([sys.executable, "-m", "pip", "install", "pygame"])
    import pygame

ASCII_CHARS = " .'`^\",:;Il!i><~+_-?][}{1)(|\\/tfjrxnuvczXYUJCLQ0OZmwqpdbkhao*#MW&8%B@$"
ASCII_CHARS_INVERTED = ASCII_CHARS[::-1]

def frame_to_ascii(frame, width=160, invert=False, color=True):
    h, w = frame.shape[:2]
    aspect = h / w
    new_h = int(width * aspect * 0.5)
    small = cv2.resize(frame, (width, new_h))
    
    if color:
        frame_rgb = cv2.cvtColor(small, cv2.COLOR_BGR2RGB)
        gray = cv2.cvtColor(small, cv2.COLOR_BGR2GRAY)
        gray = cv2.equalizeHist(gray)
        gray = cv2.normalize(gray, None, 0, 255, cv2.NORM_MINMAX)
        
        chars = ASCII_CHARS_INVERTED if invert else ASCII_CHARS
        num_chars = len(chars)
        
        lines = []
        for y, row in enumerate(gray):
            line = []
            for x, px in enumerate(row):
                idx = min(int(px) * num_chars // 256, num_chars - 1)
                r, g, b = frame_rgb[y, x]
                line.append(f"\033[38;2;{r};{g};{b}m{chars[idx]}")
            lines.append("".join(line))
        return "\033[0m\n".join(lines) + "\033[0m\n"
    else:
        gray = cv2.cvtColor(small, cv2.COLOR_BGR2GRAY)
        gray = cv2.equalizeHist(gray)
        gray = cv2.normalize(gray, None, 0, 255, cv2.NORM_MINMAX)
        
        chars = ASCII_CHARS_INVERTED if invert else ASCII_CHARS
        num_chars = len(chars)
        
        lines = []
        for row in gray:
            line = []
            for px in row:
                idx = min(int(px) * num_chars // 256, num_chars - 1)
                line.append(chars[idx])
            lines.append("".join(line))
        return "\n".join(lines) + "\n"

def play_audio(audio_path, start_time, stop_event):
    try:
        pygame.mixer.init()
        pygame.mixer.music.load(audio_path)
        pygame.mixer.music.play(start=start_time)
        while pygame.mixer.music.get_busy() and not stop_event.is_set():
            time.sleep(0.1)
        pygame.mixer.quit()
    except:
        subprocess.run(["ffplay", "-nodisp", "-autoexit", "-ss", str(start_time), audio_path],
                       stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)

def download_youtube(url, output_dir):
    ydl_opts = {
        'format': 'best[height<=720]/best',
        'outtmpl': os.path.join(output_dir, '%(title)s.%(ext)s'),
        'merge_output_format': 'mp4',
        'quiet': True,
        'retries': 10,
        'fragment_retries': 10,
        'skip_unavailable_fragments': True,
    }
    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        info = ydl.extract_info(url, download=True)
        return ydl.prepare_filename(info)

def extract_audio(video_path, audio_path):
    subprocess.run(["ffmpeg", "-y", "-i", video_path, "-vn", "-acodec", "mp3", audio_path],
                   stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)

def play_ascii_video(video_path, audio_path, width=160, invert=False, color=True):
    cap = cv2.VideoCapture(video_path)
    if not cap.isOpened():
        print("Error opening video")
        return

    actual_fps = cap.get(cv2.CAP_PROP_FPS) or 30
    frame_time = 1.0 / actual_fps
    skip_frames = max(1, int(actual_fps / 30))
    display_fps = actual_fps / skip_frames
    display_frame_time = 1.0 / display_fps
    
    extract_audio(video_path, audio_path)
    
    stop_event = threading.Event()
    audio_thread = threading.Thread(target=play_audio, args=(audio_path, 0, stop_event))
    audio_thread.daemon = True
    audio_thread.start()
    
    time.sleep(0.15)
    
    frame_count = 0
    displayed_count = 0
    next_frame_time = time.time()
    
    print("Controls: Ctrl+C to quit")
    
    try:
        while True:
            ret, frame = cap.read()
            if not ret:
                break
            
            if frame_count % skip_frames != 0:
                frame_count += 1
                continue
            
            ascii_frame = frame_to_ascii(frame, width, invert, color)
            os.system('cls' if os.name == 'nt' else 'clear')
            print(ascii_frame, end='', flush=True)
            
            frame_count += 1
            displayed_count += 1
            
            # Schedule next frame
            next_frame_time += display_frame_time
            now = time.time()
            sleep_time = next_frame_time - now
            
            if sleep_time > 0:
                time.sleep(sleep_time)
            else:
                # We're behind, resync
                next_frame_time = time.time()
                
    except KeyboardInterrupt:
        pass
    finally:
        stop_event.set()
        cap.release()
        cv2.destroyAllWindows()

def main():
    if len(sys.argv) < 2:
        print("Usage: python youtube_ascii.py <youtube_url_or_video_file> [width] [--invert] [--grayscale]")
        sys.exit(1)
    
    input_path = sys.argv[1]
    width = 160
    invert = False
    color = True
    
    for arg in sys.argv[2:]:
        if arg == "--invert":
            invert = True
        elif arg == "--grayscale":
            color = False
        else:
            try:
                width = int(arg)
            except:
                pass
    
    with tempfile.TemporaryDirectory() as tmpdir:
        audio_path = os.path.join(tmpdir, "audio.mp3")
        
        if os.path.isfile(input_path):
            print(f"Playing local video: {input_path}")
            video_path = input_path
        else:
            print("Downloading video...")
            video_path = download_youtube(input_path, tmpdir)
        
        print("Extracting audio...")
        extract_audio(video_path, audio_path)
        
        print("Playing ASCII video... Press Ctrl+C to stop")
        play_ascii_video(video_path, audio_path, width, invert, color)

if __name__ == "__main__":
    main()