import os
import json
import requests
from dotenv import load_dotenv

# Load API Key
load_dotenv()
DEEPGRAM_API_KEY = os.getenv("DEEPGRAM_API_KEY")

if not DEEPGRAM_API_KEY:
    raise ValueError("Deepgram API key not found. Check your .env file.")

# Folders
AUDIO_FOLDER = "../Audio files"
OUTPUT_FOLDER = "outputs"
os.makedirs(OUTPUT_FOLDER, exist_ok=True)


def format_time(seconds):
    """Convert seconds to mm:ss format"""
    minutes = int(seconds // 60)
    seconds = int(seconds % 60)
    return f"{minutes:02d}:{seconds:02d}"


def transcribe_audio(file_path):
    url = "https://api.deepgram.com/v1/listen?diarize=true&punctuate=true&model=nova-2"

    headers = {
        "Authorization": f"Token {DEEPGRAM_API_KEY}",
        "Content-Type": "audio/m4a"
    }

    with open(file_path, "rb") as audio:
        response = requests.post(url, headers=headers, data=audio)

    if response.status_code != 200:
        print(f"❌ Failed: {file_path}")
        print(response.text)
        return None

    return response.json()


def process_transcript(data, output_txt):
    words = data["results"]["channels"][0]["alternatives"][0]["words"]

    with open(output_txt, "w", encoding="utf-8") as f:
        current_speaker = None
        sentence = ""
        start_time = 0

        for word in words:
            speaker = word.get("speaker", 0)
            word_text = word["word"]

            if current_speaker is None:
                current_speaker = speaker
                start_time = word["start"]

            if speaker != current_speaker:
                end_time = word["start"]
                f.write(
                    f"Speaker {current_speaker} [{format_time(start_time)} - {format_time(end_time)}]: {sentence.strip()}\n"
                )
                sentence = ""
                current_speaker = speaker
                start_time = word["start"]

            sentence += word_text + " "

        # write last sentence
        if sentence:
            end_time = words[-1]["end"]
            f.write(
                f"Speaker {current_speaker} [{format_time(start_time)} - {format_time(end_time)}]: {sentence.strip()}\n"
            )


# Process all audio files
for file in os.listdir(AUDIO_FOLDER):
    if file.lower().endswith(".m4a"):
        path = os.path.join(AUDIO_FOLDER, file)
        print(f"Processing: {file}")

        result = transcribe_audio(path)
        if result:
            output_file = os.path.join(OUTPUT_FOLDER, file.replace(".m4a", ".txt"))
            process_transcript(result, output_file)
            print(f"✅ Saved: {output_file}")
