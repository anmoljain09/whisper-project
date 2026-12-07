
# 🎙️ Hinglish Audio Transcription

Convert Hindi + English mixed audio into text using **Faster-Whisper**.

A free, offline, API-key-free audio transcription project built with Python. It runs locally on your computer using CPU, without requiring an NVIDIA GPU.

## ✨ Features

- No OpenAI API key required.
- Runs locally on your PC.
- Hindi + English mixed audio transcription.
- CPU-based processing (no NVIDIA GPU required).
- Faster-Whisper with INT8 quantization.
- Automatic batch processing of multiple audio files.
- Automatic audio duration detection.
- Automatic 5-minute audio chunking.
- Generates separate TXT files for each audio file.
- Automatically detects supported audio formats.
- Preserves original audio filenames in output files.
- Automatically appends a predefined final instruction line to every transcription.
- Supports MP3, WAV, M4A, FLAC and OGG through FFmpeg.
- Temporary audio chunks are automatically deleted after processing.
- Error handling for individual audio files.
- Displays successful and failed transcription counts.
- No cloud-based transcription service required.

## 🛠️ Technologies Used

- Python 3.11
- Faster-Whisper
- CTranslate2
- FFmpeg
- FFprobe
- unittest

## 💻 System Requirements

- Windows 10 or later
- Python 3.11
- Minimum 4 GB RAM (8 GB or more recommended)
- Internet connection for initial model download
- FFmpeg and FFprobe installed and available in PATH

## 📁 Project Structure

```text
Whisper-project/
│
├── audio/
│   ├── video1.mp3
│   ├── video2.mp3
│   └── video3.mp3
│
├── output/
│   ├── video1.txt
│   ├── video2.txt
│   └── video3.txt
│
├── temp_chunks/
│
├── versions/
│   ├── v1_single_audio.py
│   └── v2_batch_transcription.py
│
├── tests/
│   └── test_transcribe.py
│
├── venv/
│
├── transcribe.py
├── pyproject.toml
├── requirements.txt
├── README.md
├── LICENSE
└── .gitignore
```

> `venv/` and `temp_chunks/` are local folders. They are not uploaded to GitHub (they are listed in `.gitignore`). `temp_chunks/` is created automatically while the script runs and is deleted after processing.

> **Note:** The `versions/` folder contains previous versions of the project (V1 and V2), preserved for historical reference and development history only. These files are not required to run the current project. The latest implementation is maintained in `transcribe.py`.

## 🚀 Installation

### 1. Clone the repository

```bash
git clone https://github.com/anmoljain09/whisper-project.git
cd whisper-project
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

### 3. Activate the virtual environment

**Windows PowerShell:**

```powershell
venv\Scripts\activate
```

### 4. Install and Verify Python Dependencies

Install the required Python dependencies:

```bash
pip install -r requirements.txt
```

Verify installation (e.g., Faster-Whisper):

```powershell
python -c "from faster_whisper import WhisperModel; print('Faster-Whisper installed successfully!')"
```

If the installation is successful, you will see:

```text
Faster-Whisper installed successfully!
```

### 5. Install FFmpeg

Install FFmpeg and make sure both `ffmpeg` and `ffprobe` are available in your system PATH.

Verify installation:

```bash
ffmpeg -version
ffprobe -version
```

## 🎧 Add Audio Files

Place all your audio files inside the `audio` folder.

**Example audio files:**

```text
audio/
├── video1.mp3
├── video2.mp3
├── How Java Works Java Tutorial Series.mp3
└── Java Tutorials For Beginners In Hindi.mp3
```

The script automatically scans the audio folder and detects supported audio formats:

- MP3
- WAV
- M4A
- FLAC
- OGG

There is no need to manually specify individual audio filenames.

The script automatically generates corresponding TXT filenames.

**Example:**

```text
How Java Works Java Tutorial Series.mp3
                  ↓
How Java Works Java Tutorial Series.txt
```

Spaces in filenames are supported.

## 🔁 How to Run Again After Closing VS Code

After completing the initial setup, you do not need to install dependencies or download the model again.

Whenever you close VS Code or restart your PC, follow these steps to run the project again.

### 1. Open the Project in VS Code

Open your `whisper-project` folder in VS Code.

### 2. Activate the Virtual Environment

Open the VS Code terminal (PowerShell) and run:

```powershell
.\venv\Scripts\Activate.ps1
```

### 3. Verify Faster-Whisper Installation (Optional)

To check whether Faster-Whisper is installed correctly, run:

```powershell
python -c "from faster_whisper import WhisperModel; print('Faster-Whisper installed successfully!')"
```

### 4. Run the Transcription Script

```powershell
python transcribe.py
```

**Important Notes:**

- Activate the virtual environment every time you open a new VS Code terminal.
- You do not need to reinstall Python dependencies every time.
- You do not need to download the Whisper model again once it has been downloaded.
- Simply activate `venv` and run `transcribe.py` to start transcription again.
- Make sure all your audio files are available in the `audio` folder.

## ▶️ Run Batch Transcription

Run the following command:

```bash
python transcribe.py
```

On the first run, Faster-Whisper automatically downloads the BASE model.

After the model is downloaded, transcription can run offline.

The script automatically:

- Scans the audio folder.
- Finds all supported audio files.
- Processes them one by one.
- Generates a separate TXT file for each audio file.
- Displays the final processing summary.

## ⚙️ Configuration

Current settings in `transcribe.py`:

| Setting | Value |
|---|---|
| Model Size | BASE |
| Device | CPU |
| Compute Type | INT8 |
| CPU Threads | 2 |
| Chunk Length | 300 seconds (5 minutes) |
| Beam Size | 3 |
| Language | Hindi |
| VAD Filter | Enabled |
| Supported Formats | MP3, WAV, M4A, FLAC, OGG |
| Processing Mode | Batch Processing |

## 🔄 How It Works – Algorithm (45 Steps)

1. Activate the Python virtual environment.
2. Check whether Faster-Whisper and required libraries are installed.
3. Import the required Python libraries.
4. Define input, output, and temporary folder paths.
5. Set chunk length to 300 seconds (5 minutes).
6. Configure the Faster-Whisper BASE model and INT8 computation.
7. Define the final instruction line to append to each transcription.
8. Create the required output and temporary folders.
9. Display the batch transcription program header.
10. Load the Faster-Whisper BASE model only once.
11. Scan the audio folder for supported audio files (MP3, WAV, M4A, FLAC, OGG).
12. Sort the audio filenames alphabetically.
13. Calculate the total number of audio files found.
14. Initialize successful, failed, and generated-file counters.
15. Start processing audio files one by one using an outer loop.
16. Display the current audio filename and processing number.
17. Generate the corresponding output `.txt` filename.
18. Check whether the input audio file exists.
19. Use FFprobe to calculate the audio duration.
20. Calculate the total number of 5-minute chunks using the ceiling function.
21. Clear any previous transcription content from the output file.
22. Start processing the current audio file's chunks using an inner loop.
23. Use FFmpeg to split each audio segment into a WAV file.
24. Convert each chunk to mono audio with a 16 kHz sampling rate.
25. Transcribe each WAV chunk using Faster-Whisper.
26. Apply Hindi language settings, beam size 3, and VAD filtering.
27. Append the transcribed text to the corresponding output file.
28. Add a separate part heading for each processed chunk.
29. Delete the processed temporary WAV file.
30. Display the completion message for each chunk.
31. Repeat the chunk-processing loop until all chunks of the current audio file are transcribed.
32. Append the predefined final instruction line to the transcription file.
33. Display the final instruction confirmation message.
34. Display the saved transcription file path.
35. Increase the successful transcription counter and record the generated filename.
36. If an error occurs, display the error message and increase the failed counter.
37. Clean up any remaining temporary WAV files after each audio file.
38. Repeat the outer loop until all audio files have been processed.
39. Remove the temporary chunks folder.
40. Display the final batch processing summary.
41. Display the total number of audio files processed.
42. Display the number of successful and failed transcriptions.
43. Display the output folder path.
44. List all successfully generated transcription files.
45. Display the final completion message.

## 📄 Output

The transcriptions are automatically saved inside the `output` folder.

Each audio file gets its own TXT file with the same filename.

**Example:**

```text
audio/
├── video1.mp3
├── video2.mp3
└── video3.mp3

output/
├── video1.txt
├── video2.txt
└── video3.txt
```

**Example transcription file:**

```text
HINGLISH AUDIO TRANSCRIPTION

--- Part 1 ---
Your first audio chunk transcription...

--- Part 2 ---
Your second audio chunk transcription...

--- Part 3 ---
Your last audio chunk transcription...

audio to text kia hai bhai, filter krke .md diyo
```

The predefined final instruction line is automatically appended after all chunks of each successfully processed audio file.

## 🖥️ Expected Console Output

```text
(venv) PS C:\Whisper_Project> python transcribe.py

========================================
   FASTER-WHISPER BATCH TRANSCRIPTION
========================================

Loading Faster-Whisper BASE model...

Model loaded successfully!

Scanning audio folder...

Total audio files found: 3

----------------------------------------
Processing File 1/3: video1.mp3
----------------------------------------

Checking audio duration...

Audio duration: 15.0 minutes
Total chunks: 3

Processing part 1/3...
Part 1 completed.

Processing part 2/3...
Part 2 completed.

Processing part 3/3...
Part 3 completed.

Successfully added "audio to text kia hai bhai, filter krke .md diyo"

Transcription saved: output\video1.txt

----------------------------------------
Processing File 2/3: video2.mp3
----------------------------------------

Checking audio duration...

Audio duration: 10.0 minutes
Total chunks: 2

Processing part 1/2...
Part 1 completed.

Processing part 2/2...
Part 2 completed.

Successfully added "audio to text kia hai bhai, filter krke .md diyo"

Transcription saved: output\video2.txt

----------------------------------------
Processing File 3/3: video3.mp3
----------------------------------------

Checking audio duration...

Audio duration: 20.0 minutes
Total chunks: 4

Processing part 1/4...
Part 1 completed.

Processing part 2/4...
Part 2 completed.

Processing part 3/4...
Part 3 completed.

Processing part 4/4...
Part 4 completed.

Successfully added "audio to text kia hai bhai, filter krke .md diyo"

Transcription saved: output\video3.txt

========================================
       ALL TASKS COMPLETED!
========================================

Total files processed: 3
Successful transcriptions: 3
Failed files: 0

Output Folder: output\

Generated Files:
1. video1.txt
2. video2.txt
3. video3.txt

========================================
```

## 🧪 Running Tests

The tests verify the audio folder, output folder, supported audio files and their corresponding generated transcription files.

Before running the tests:

1. Place your audio files inside the `audio` folder.
2. Run the transcription:

```powershell
python transcribe.py
```

3. Run the tests from the project root folder:

```powershell
python -m unittest discover -s tests -v
```

**Expected output:**

```text
test_audio_folder_exists ... ok
test_output_folder_exists ... ok
test_audio_files_exist ... ok
test_transcription_files_exist ... ok
test_transcription_files_not_empty ... ok

Ran 5 tests

OK
```

**Note:** The tests verify the existence of the audio folder, output folder, supported audio files and their corresponding transcription files. They do not execute the actual audio transcription process. The audio files and generated transcription files are not uploaded to GitHub (they are listed in .gitignore). Therefore, the tests will fail on a fresh clone until you add audio files inside the audio folder and run transcribe.py successfully.

## 🔒 Privacy

- Audio is processed locally on your computer.
- No OpenAI API key is required.
- No cloud transcription API is used.
- The Whisper model is downloaded initially from Hugging Face.
- Once the model is downloaded, transcription can run without an internet connection.

## ⚠️ Limitations

- Transcription speed depends on CPU performance.
- Systems with 4 GB RAM may experience memory limitations.
- Hinglish accuracy depends on audio quality, background noise and pronunciation.
- Hindi language selection may not perfectly recognize every English word.
- Output is written in Devanagari (Hindi) script because the language is fixed to Hindi. English words may also appear in Devanagari.
- The BASE model is fast but its Hindi accuracy is limited. For better accuracy, try `MODEL_SIZE = "small"` in `transcribe.py` (it will be slower).
- Longer audio files require more processing time.
- The first execution requires an internet connection to download the model.
- If two audio files have the same filename but different extensions, their output TXT filenames may conflict.

## 📜 License

MIT License (project code).

See the `LICENSE` file for details.

---

**Made with ❤️ using Python and Faster-Whisper**

**Version 2.0 – Batch Audio Transcription**
