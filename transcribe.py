import json
import os
import argparse
from faster_whisper import WhisperModel

def transcribe_audio(audio_path, model_size="base", output_json="lyrics.json", language=None, prompt=None):
    """
    Transcribes the audio file and saves the segments with timestamps to a JSON file.
    """
    if not os.path.exists(audio_path):
        print(f"Error: File {audio_path} not found.")
        return

    print(f"Loading Whisper model '{model_size}'...")
    # Force CPU to avoid CUDA library issues
    model = WhisperModel(model_size, device="cpu", compute_type="int8")

    print(f"Transcribing {audio_path}...")
    # word_timestamps=True allows for even finer granularity if needed, 
    # but segments are usually enough for lyrics.
    segments, info = model.transcribe(
        audio_path, 
        beam_size=5, 
        word_timestamps=True,
        language=language,
        initial_prompt=prompt
    )

    print(f"Detected language: {info.language} with probability {info.language_probability:.2f}")

    lyrics = []
    for segment in segments:
        lyrics.append({
            "start": round(segment.start, 3),
            "end": round(segment.end, 3),
            "text": segment.text.strip()
        })
        print(f"[{segment.start:.2f}s -> {segment.end:.2f}s] {segment.text}")

    with open(output_json, "w", encoding="utf-8") as f:
        json.dump(lyrics, f, indent=4, ensure_ascii=False)

    print(f"Successfully saved lyrics to {output_json}")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Extract lyrics with timestamps from an MP3 file.")
    parser.add_argument("input", help="Path to the input MP3 file")
    parser.add_argument("--model", default="base", help="Whisper model size (tiny, base, small, medium, large-v3)")
    parser.add_argument("--output", default="lyrics.json", help="Path to the output JSON file")
    parser.add_argument("--language", default=None, help="Force language (e.g., 'hi' for Hindi, 'en' for English)")
    parser.add_argument("--prompt", default=None, help="Initial prompt to guide transcription style/context")

    args = parser.parse_args()
    transcribe_audio(args.input, args.model, args.output, args.language, args.prompt)
