# Audio to Synchronized Lyrics

This project extracts lyrics with accurate timestamps from MP3 files using OpenAI's Whisper (via `faster-whisper`). The output is a well-structured `lyrics.json` file, perfect for Remotion video projects.

## Features
- **Accurate Timestamps**: Uses word-level timestamps (segments) for precise synchronization.
- **Multi-language Support**: Automatically detects and transcribes Marathi, Hindi, English, and more.
- **Optimized for Remotion**: JSON structure is designed for easy integration into video components.

## Prerequisites
- Python 3.8+
- FFmpeg (Must be installed and in your system PATH)

## Folder Structure
- `input/`: Place your MP3 files here.
- `output/`: Generated videos will be saved here.
- `video/`: The Remotion project source code.

## Setup
1. Clone or copy this directory.
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## Usage
1. Place your song in the `input/` folder (e.g., `input/song.mp3`).
2. Run the transcription script:
   ```bash
   python transcribe.py input/song.mp3
   ```
3. To render the video, go to the `video/` folder and run:
   ```bash
   npm run build
   ```
   The video will be saved in the `output/` folder.

### Advanced Options
- Change model size (tiny, base, small, medium, large-v3):
  ```bash
  python transcribe.py song.mp3 --model small
  ```
- Specify output file:
  ```bash
  python transcribe.py song.mp3 --output my_lyrics.json
  ```

## Output Format (lyrics.json)
```json
[
    {
        "start": 0.0,
        "end": 2.5,
        "text": "The first line of the song"
    },
    ...
]
```
