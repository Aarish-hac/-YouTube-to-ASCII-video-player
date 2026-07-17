# YouTube ASCII Video Player

A Python script that converts YouTube videos (or local video files) into real-time colored ASCII art with synchronized audio playback.

## Features

- **True-color ASCII output** - Each character rendered with its exact RGB color via ANSI escape codes
- **Synchronized audio** - Uses pygame/ffplay for audio playback synced to video frames
- **High contrast mode** - `--invert` flag for better visibility on dark terminals
- **High-res mode** - `--high-res` uses half-block characters for 2x vertical resolution
- **Flexible input** - Accepts YouTube URLs or local video file paths
- **Adjustable width** - Set terminal width (default 160 cols)

## Requirements

- Python 3.8+
- ffmpeg (system dependency)
- Python packages: `yt-dlp`, `opencv-python`, `numpy`, `pygame`

## Installation

```bash
# Install ffmpeg first
winget install ffmpeg

# Install Python dependencies
pip install -r requirements.txt
```

## Usage

```bash
# Play YouTube video
python youtube_ascii.py "https://youtube.com/watch?v=VIDEO_ID" 160 --invert

# Play local video file
python youtube_ascii.py "video.mp4" 200 --invert

# Grayscale mode (no color)
python youtube_ascii.py "https://youtube.com/watch?v=..." 160 --grayscale

# High-res mode (2x vertical detail)
python youtube_ascii.py "https://youtube.com/watch?v=..." 160 --high-res
```

## Controls

- `Ctrl+C` - Stop playback

## How it Works

1. Downloads video via `yt-dlp` (or uses local file)
2. Extracts audio to MP3 via `ffmpeg`
3. Reads video frames with OpenCV
4. Converts each frame to colored ASCII using histogram equalization for contrast
5. Plays audio in background thread while rendering frames at ~30fps
6. Clears terminal and prints each frame for animation effect

## Example Output

```
░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░
░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░
░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░
░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░
░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░
░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░
░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░
░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░
░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░
░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░
░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░
░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░
░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░
░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░
░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░
░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░
░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░
░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░
```

Each character rendered in its true color from the video frame.