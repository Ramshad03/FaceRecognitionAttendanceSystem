# Face Recognition Attendance System

A Python attendance application that recognizes enrolled students through a webcam and displays their details. Attendance counts and the last attendance time are stored locally in `studentData.json`.

## Features

- Live webcam face recognition using OpenCV and face_recognition
- Student details and attendance count displayed in a graphical interface
- Local JSON storage for student records
- A 30-second interval before the same student's attendance can be counted again

## Project files

| File or folder | Purpose |
| --- | --- |
| `main.py` | Runs the webcam attendance interface |
| `EncodeGenerator.py` | Generates face encodings from images |
| `EncodeFile.p` | Saved face encodings and student IDs |
| `AddDatatoDatabase.py` | Writes example student records to the JSON file |
| `studentData.json` | Student details and attendance records |
| `Images/` | Student photos named by student ID |
| `Resources/` | Interface background and mode images |

## Setup

Use Python 3 with a working webcam. From the project directory, create and activate a virtual environment.

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install opencv-python cvzone face-recognition numpy
```

The `face-recognition` package uses dlib, which may require a C++ build environment on some platforms.

## Run

From the project directory, start the application.

```powershell
python main.py
```

Allow camera access if prompted. Stop the program with Ctrl+C in the terminal.

## Add students

1. Place a clear photo in `Images/` using the student ID as the filename, for example `123456.png`.
2. Add a matching entry to `studentData.json` with the same fields as the existing records.
3. Regenerate the encodings with `python EncodeGenerator.py`.
4. Start the application with `python main.py`.

The generator expects each image to contain a detectable face. Running `AddDatatoDatabase.py` overwrites the JSON file with its example records.
