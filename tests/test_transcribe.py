
"""
HINGLISH AUDIO TRANSCRIPTION - TESTING
======================================

This file contains basic unit tests for the project.
The project includes basic unit tests using Python's built-in `unittest` framework.

tests/
│
└── test_transcribe.py

CURRENT TESTS
-------------
1. Verify that the audio folder exists.
2. Verify that the output directory exists.
3. Verify that supported audio files are available.
4. Verify that transcription files have been generated.
5. Verify that transcription files are not empty.

FUTURE TESTING IMPROVEMENTS
---------------------------
If the project is expanded in the future, the testing structure
can be extended as follows:

tests/
│
├── test_transcribe.py
├── test_audio.py
├── test_output.py
└── test_dependencies.py

Planned Improvements:

1. test_audio.py
   - Validate audio file existence.
   - Check supported audio formats.
   - Verify that audio files are not empty.

2. test_output.py
   - Verify output directory creation.
   - Check transcription file generation.
   - Validate transcription content.
   - Verify output files are not empty.

3. test_dependencies.py
   - Verify Faster-Whisper installation.
   - Check FFmpeg availability.
   - Check FFprobe availability.

4. test_transcribe.py
   - Test transcription configuration.
   - Test audio chunking functionality.
   - Test error handling.
   - Verify temporary file cleanup.

EXECUTING TESTS
---------------
Activate the virtual environment:

    .\\venv\\Scripts\\Activate.ps1

Run all tests:

    python -m unittest discover -s tests -v

EXPECTED OUTPUT
---------------
test_audio_folder_exists ... ok
test_output_folder_exists ... ok
test_audio_files_exist ... ok
test_transcription_files_exist ... ok
test_transcription_files_not_empty ... ok

Ran 5 tests

OK

NOTE
----
This is a small project, so the current basic tests are sufficient.

Additional tests can be introduced if new features or functionality
are added in the future.

These tests verify existing files and directories. They do not
execute the actual audio transcription process.

"""

import os
import unittest

AUDIO_FOLDER = "audio"
OUTPUT_FOLDER = "output"

SUPPORTED_FORMATS = (".mp3", ".wav", ".m4a", ".flac", ".ogg")


class TestTranscription(unittest.TestCase):

    def test_audio_folder_exists(self):
        self.assertTrue(
            os.path.isdir(AUDIO_FOLDER),
            "Audio folder not found!"
        )

    def test_output_folder_exists(self):
        self.assertTrue(
            os.path.isdir(OUTPUT_FOLDER),
            "Output folder not found!"
        )

    def test_audio_files_exist(self):
        audio_files = [
            file for file in os.listdir(AUDIO_FOLDER)
            if file.lower().endswith(SUPPORTED_FORMATS)
        ]

        self.assertGreater(
            len(audio_files), 0,
            "No supported audio files found!"
        )

    def test_transcription_files_exist(self):
        audio_files = [
            file for file in os.listdir(AUDIO_FOLDER)
            if file.lower().endswith(SUPPORTED_FORMATS)
        ]

        for audio_name in audio_files:
            output_name = os.path.splitext(audio_name)[0] + ".txt"
            output_file = os.path.join(OUTPUT_FOLDER, output_name)

            self.assertTrue(
                os.path.isfile(output_file),
                f"Transcription not generated for {audio_name}!"
            )

    def test_transcription_files_not_empty(self):
        audio_files = [
            file for file in os.listdir(AUDIO_FOLDER)
            if file.lower().endswith(SUPPORTED_FORMATS)
        ]

        for audio_name in audio_files:
            output_name = os.path.splitext(audio_name)[0] + ".txt"
            output_file = os.path.join(OUTPUT_FOLDER, output_name)

            if os.path.isfile(output_file):
                self.assertGreater(
                    os.path.getsize(output_file), 0,
                    f"Transcription file is empty: {output_name}"
                )


if __name__ == "__main__":
    unittest.main()
