import os
import sys
import traceback
from df.enhance import init_df, load_audio, enhance, save_audio

def main():
    # Base folder where your project lives
    base_dir = r"C:\Users\user\Downloads\Clean any mp3"

    # Input and output paths
    wav_dir     = os.path.join(base_dir, "Mp3 to Wave")
    cleaned_dir = os.path.join(base_dir, "Cleaned")
    os.makedirs(cleaned_dir, exist_ok=True)

    # Initialize the DeepFilterNet2 model and state
    print("🧠 Initializing DeepFilterNet2...")
    model, df_state, _ = init_df()

    # Process each WAV file
    print(f"🔁 Starting denoising for files in: {wav_dir}")
    for fname in sorted(os.listdir(wav_dir)):
        if not fname.lower().endswith(".wav"):
            continue

        wav_path     = os.path.join(wav_dir, fname)
        cleaned_path = os.path.join(cleaned_dir, fname)

        try:
            # Load audio at the model’s sample rate
            audio_data, _ = load_audio(wav_path, sr=df_state.sr())

            # Enhance (denoise) the waveform
            enhanced = enhance(model, df_state, audio_data)

            # Write the cleaned output
            save_audio(cleaned_path, enhanced, df_state.sr())

            print(f"✅ Cleaned and saved: {fname}")

        except Exception as exc:
            print(f"❌ Failed to process {fname}: {exc}")
            traceback.print_exc(file=sys.stdout)

    print("🎉 All WAV files processed. Cleaned files are in:", cleaned_dir)


if __name__ == "__main__":
    main()
