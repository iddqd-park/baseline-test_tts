import csv
import os
import requests
import time
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# --- Configuration ---
# API Key: Get from https://elevenlabs.io/
# You can set this as an environment variable or paste it here directly.
API_KEY = os.environ.get("ELEVENLABS_API_KEY") 

# You can find more voice IDs in the ElevenLabs API documentation or your VoiceLab.
# VOICE_ID = "CwhRBWXzGAHq8TQ4Fs17" 
VOICE_ID = "EkK5I93UQWFDigLMpZcX"


INPUT_CSV_FILE = 'script.csv'
OUTPUT_DIR = 'tts'

# ElevenLabs API Endpoint
TTS_URL = f"https://api.elevenlabs.io/v1/text-to-speech/{VOICE_ID}"

def generate_tts(text, output_filename):
    """
    Generates TTS for the given text and saves it to the output filename.
    """
    headers = {
        "Accept": "audio/mpeg",
        "Content-Type": "application/json",
        "xi-api-key": API_KEY
    }

    data = {
        "text": text,
        "model_id": "eleven_flash_v2_5",
        "voice_settings": {
            "stability": 0.5,
            "similarity_boost": 0.5
        }
    }

    try:
        response = requests.post(TTS_URL, json=data, headers=headers)
        
        if response.status_code == 200:
            with open(output_filename, 'wb') as f:
                f.write(response.content)
            print(f"✅ Saved: {output_filename}")
            return True
        else:
            print(f"❌ Error: {response.status_code} - {response.text}")
            return False
    except Exception as e:
        print(f"❌ Exception: {e}")
        return False

def main():
    if not API_KEY:
        print("⚠️  Please set your ElevenLabs API Key in the .env file or environment variable 'ELEVENLABS_API_KEY'.")
        return

    # Create output directory if it doesn't exist
    if not os.path.exists(OUTPUT_DIR):
        os.makedirs(OUTPUT_DIR)
        print(f"📂 Created directory: {OUTPUT_DIR}")

    if not os.path.exists(INPUT_CSV_FILE):
        print(f"❌ Error: '{INPUT_CSV_FILE}' not found.")
        return

    print(f"🚀 Starting TTS generation from '{INPUT_CSV_FILE}'...")

    with open(INPUT_CSV_FILE, 'r', encoding='utf-8') as f:
        reader = csv.reader(f)
        
        # Skip header if it exists
        header = next(reader, None)
        # Check if the first row looks like a header (optional, but good practice based on user's file)
        # The user's file has 'code,num,sentence' as header.
        if header and header[0].strip().lower() == 'code':
             pass
        else:
            # If no header, reset file pointer (though user said there is a header)
            # But based on view_file, there IS a header: code,num,sentence
            # So we just skipped it. If the first line wasn't header, we might miss data.
            # Given the user request and file content, we can assume header exists.
            pass

        for row in reader:
            if not row or len(row) < 3:
                continue

            # CSV Columns: code, num, sentence
            code = row[0].strip()
            num = row[1].strip()
            sentence = row[2].strip()

            # Construct output filename: {code}_{num}.mp3
            filename = os.path.join(OUTPUT_DIR, f"{code}_{num}.mp3")
            
            if not os.path.exists(filename):
                print(f"Processing {code}_{num}: {sentence}")
                if generate_tts(sentence, filename):
                    # Sleep to avoid hitting rate limits too hard
                    time.sleep(0.2)
            else:
                print(f"Skipping {code}_{num} (already exists)")

    print("🎉 All done!")

if __name__ == "__main__":
    main()