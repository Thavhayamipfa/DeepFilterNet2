import os
from pydub import AudioSegment

# 📁 Folder paths
base_dir = r"C:\Users\user\Downloads\Clean any mp3"
raw_mp3_dir = os.path.join(base_dir, "Raw MP3")
wav_dir = os.path.join(base_dir, "Mp3 to Wave")

# 🔁 Convert all MP3s to WAV
for filename in os.listdir(raw_mp3_dir):
    if filename.lower().endswith(".mp3"):
        mp3_path = os.path.join(raw_mp3_dir, filename)
        wav_filename = os.path.splitext(filename)[0] + ".wav"
        wav_path = os.path.join(wav_dir, wav_filename)

        audio = AudioSegment.from_mp3(mp3_path)
        audio.export(wav_path, format="wav")
        print(f"✅ Converted: {filename} → {wav_filename}")

print("🎉 All MP3 files converted to WAV.")
