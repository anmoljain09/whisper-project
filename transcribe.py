# v2 - multi audio processing

# .\venv\Scripts\Activate.ps1
# python -c "from faster_whisper import WhisperModel; print('Faster-Whisper installed successfully!')"
# python transcribe.py

from faster_whisper import WhisperModel
import os
import subprocess
import math

# File locations
AUDIO_FOLDER = "audio"
OUTPUT_FOLDER = "output"
TEMP_FOLDER = "temp_chunks"

# Settings
CHUNK_LENGTH = 300  # Fixed 5 minutes
MODEL_SIZE = "base"
COMPUTE_TYPE = "int8"

# Final line to append
FINAL_LINE = "audio to text kia hai bhai, filter krke .md diyo"

# Create folders
os.makedirs(OUTPUT_FOLDER, exist_ok=True)
os.makedirs(TEMP_FOLDER, exist_ok=True)

print("\n========================================")
print("   FASTER-WHISPER BATCH TRANSCRIPTION")
print("========================================")

# Load model only once
print("\nLoading Faster-Whisper BASE model...")

model = WhisperModel(
    MODEL_SIZE,
    device="cpu",
    compute_type=COMPUTE_TYPE,
    cpu_threads=2
)

print("\nModel loaded successfully!")

# Scan audio folder
print("\nScanning audio folder...")

audio_files = [
    file for file in os.listdir(AUDIO_FOLDER)
    if file.lower().endswith((".mp3", ".wav", ".m4a", ".flac", ".ogg"))
]

audio_files.sort()

total_files = len(audio_files)

print(f"\nTotal audio files found: {total_files}")

# Counters
successful = 0
failed = 0
generated_files = []

# Process each audio file
for file_index, audio_name in enumerate(audio_files, start=1):

    print("\n----------------------------------------")
    print(f"Processing File {file_index}/{total_files}: {audio_name}")
    print("----------------------------------------")

    try:

        AUDIO_FILE = os.path.join(AUDIO_FOLDER, audio_name)

        # Generate output filename
        output_name = os.path.splitext(audio_name)[0] + ".txt"

        OUTPUT_FILE = os.path.join(
            OUTPUT_FOLDER,
            output_name
        )

        # Check audio file
        if not os.path.exists(AUDIO_FILE):
            raise FileNotFoundError("Audio file not found!")

        # Get audio duration
        print("\nChecking audio duration...")

        info = subprocess.run(
            [
                "ffprobe", "-v", "error",
                "-show_entries", "format=duration",
                "-of", "default=noprint_wrappers=1:nokey=1",
                AUDIO_FILE
            ],
            capture_output=True,
            text=True,
            check=True
        )

        duration = float(info.stdout.strip())

        # Calculate chunks automatically
        total_chunks = math.ceil(duration / CHUNK_LENGTH)

        print(f"\nAudio duration: {duration / 60:.1f} minutes")
        print(f"Total chunks: {total_chunks}")

        # Clear previous output
        with open(OUTPUT_FILE, "w", encoding="utf-8") as f:
            f.write("HINGLISH AUDIO TRANSCRIPTION\n\n")

        # Process chunks
        for i, start in enumerate(
            range(0, math.ceil(duration), CHUNK_LENGTH)
        ):

            print(f"\nProcessing part {i + 1}/{total_chunks}...")

            chunk_file = os.path.join(
                TEMP_FOLDER,
                f"part_{i + 1}.wav"
            )

            subprocess.run(
                [
                    "ffmpeg", "-y",
                    "-ss", str(start),
                    "-i", AUDIO_FILE,
                    "-t", str(CHUNK_LENGTH),
                    "-vn",
                    "-ac", "1",
                    "-ar", "16000",
                    chunk_file
                ],
                stdout=subprocess.DEVNULL,
                stderr=subprocess.DEVNULL,
                check=True
            )

            segments, metadata = model.transcribe(
                chunk_file,
                task="transcribe",
                language="hi",
                beam_size=3,
                vad_filter=True
            )

            with open(OUTPUT_FILE, "a", encoding="utf-8") as f:

                f.write(f"\n--- Part {i + 1} ---\n")

                for segment in segments:
                    f.write(segment.text.strip() + " ")

                f.write("\n")

            os.remove(chunk_file)

            print(f"Part {i + 1} completed.")

        # Add final line after all chunks
        with open(OUTPUT_FILE, "a", encoding="utf-8") as f:
            f.write("\n" + FINAL_LINE + "\n")

        print(f'\nSuccessfully added "{FINAL_LINE}"')

        print(f"\nTranscription saved: {OUTPUT_FILE}")

        successful += 1
        generated_files.append(output_name)

    except Exception as e:

        print(f"\nERROR processing {audio_name}: {e}")
        failed += 1

    finally:

        # Clean remaining temporary WAV files
        for temp_file in os.listdir(TEMP_FOLDER):

            temp_path = os.path.join(TEMP_FOLDER, temp_file)

            if os.path.isfile(temp_path):
                os.remove(temp_path)


# Remove temporary folder
os.rmdir(TEMP_FOLDER)

# Final summary
print("\n========================================")
print("       ALL TASKS COMPLETED!")
print("========================================")

print(f"\nTotal files processed: {total_files}")
print(f"Successful transcriptions: {successful}")
print(f"Failed files: {failed}")

print(f"\nOutput Folder: {OUTPUT_FOLDER}/")

print("\nGenerated Files:")

for index, filename in enumerate(generated_files, start=1):
    print(f"{index}. {filename}")

print("\n========================================")
