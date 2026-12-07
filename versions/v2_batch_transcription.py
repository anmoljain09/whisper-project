# v2 - multi audio processing - but iss v2 me text file k end me final line ni thi "audio to text kia hai bhai, filter krke .md diyo" toh wapus update kia (for ease purpose)

# Algorithm Steps (Short Hinglish) - final line wala step abhi is code me ni hai woh transcribe.py me daal diya baad me

# 1. Activate the Python virtual environment.
# 2. Check whether Faster-Whisper and required libraries are installed.
# 3. Import the required Python libraries.
# 4. Define input, output, and temporary folder paths.
# 5. Set chunk length to 300 seconds (5 minutes).
# 6. Configure the Faster-Whisper BASE model and INT8 computation.
# 7. Define the final instruction line to append to each transcription.
# 8. Create the required output and temporary folders.
# 9. Display the batch transcription program header.
# 10. Load the Faster-Whisper BASE model only once.
# 11. Scan the audio folder for supported audio files (MP3, WAV, M4A, FLAC, OGG).
# 12. Sort the audio filenames alphabetically.
# 13. Calculate the total number of audio files found.
# 14. Initialize successful, failed, and generated-file counters.
# 15. Start processing audio files one by one using an outer loop.
# 16. Display the current audio filename and processing number.
# 17. Generate the corresponding output `.txt` filename.
# 18. Check whether the input audio file exists.
# 19. Use FFprobe to calculate the audio duration.
# 20. Calculate the total number of 5-minute chunks using the ceiling function.
# 21. Clear any previous transcription content from the output file.
# 22. Start processing the current audio file's chunks using an inner loop.
# 23. Use FFmpeg to split each audio segment into a WAV file.
# 24. Convert each chunk to mono audio with a 16 kHz sampling rate.
# 25. Transcribe each WAV chunk using Faster-Whisper.
# 26. Apply Hindi language settings, beam size 3, and VAD filtering.
# 27. Append the transcribed text to the corresponding output file.
# 28. Add a separate part heading for each processed chunk.
# 29. Delete the processed temporary WAV file.
# 30. Display the completion message for each chunk.
# 31. Repeat the chunk-processing loop until all chunks of the current audio file are transcribed.
# 32. Append the predefined final instruction line to the transcription file.
# 33. Display the final instruction confirmation message.
# 34. Display the saved transcription file path.
# 35. Increase the successful transcription counter and record the generated filename.
# 36. If an error occurs, display the error message and increase the failed counter.
# 37. Clean up any remaining temporary WAV files after each audio file.
# 38. Repeat the outer loop until all audio files have been processed.
# 39. Remove the temporary chunks folder.
# 40. Display the final batch processing summary.
# 41. Display the total number of audio files processed.
# 42. Display the number of successful and failed transcriptions.
# 43. Display the output folder path.
# 44. List all successfully generated transcription files.
# 45. Display the final completion message.


'''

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

'''