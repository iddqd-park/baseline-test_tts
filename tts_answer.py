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
VOICE_ID = "JBFqnCBsd6RMkjVDRZzb" # George

OUTPUT_DIR = 'tts_answer'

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

    # Hardcoded list of words
    words = "system,cells,interlinked,within,stem,dreadfully,distinct,dark,fountain".split(",")

    print(f"🚀 Starting TTS generation for words: {words}...")

    for word in words:
        word = word.strip()
        if not word:
            continue

        # Construct output filename: _answer_{word}.mp3
        filename = os.path.join(OUTPUT_DIR, f"_answer_{word}.mp3")
        
        if not os.path.exists(filename):
            print(f"Processing {word} -> {filename}")
            if generate_tts(word + ".", filename):
                # Sleep to avoid hitting rate limits too hard
                time.sleep(0.2)
        else:
            print(f"Skipping {word} (already exists)")

    print("🎉 All done!")

if __name__ == "__main__":
    main()
