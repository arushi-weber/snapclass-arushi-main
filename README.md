
# SnapClass – AI-Powered Smart Attendance System

SnapClass is an AI-powered attendance management application that automates classroom attendance using facial recognition and voice recognition.

It provides separate dashboards for teachers and students, QR-based subject enrollment, FaceID login, and digital attendance records. The application supports both desktop and mobile devices.

## Live Application

**Try SnapClass:** [https://snapclass-arushi-main.streamlit.app/](https://snapclass-arushi-main.streamlit.app/)

## Problem Statement

Traditional attendance systems require teachers to manually call student names and maintain attendance records, which consumes classroom time.

SnapClass simplifies this process by using AI to identify students through classroom photographs or voice recordings and automatically generate attendance results.

## Key Features

- AI-based facial recognition attendance
- Voice-based attendance using speaker recognition
- Student registration and FaceID login
- Teacher registration and login
- QR code and subject code-based enrollment
- Subject and classroom management
- Attendance review before confirmation
- Digital attendance records
- Supabase database integration
- Responsive desktop and mobile interface

## How to Use SnapClass

Open the [live application](https://snapclass-arushi-main.streamlit.app/) and select either the Teacher Portal or the Student Portal.

### 1. Teacher Registration and Login

For new teachers:

1. Open the Teacher Portal.
2. Select Register Instead.
3. Enter your email, username, full name and password.
4. Confirm your password.
5. Click Register.
6. Log in using your registered email and password.

For existing teachers, directly log in using your email and password.

### 2. Create a Subject

After logging in as a teacher:

1. Open Manage Subjects.
2. Click Create New Subject.
3. Enter the subject code, subject name and section.
4. Click Create Subject Now.
5. Share the generated QR code or subject code with students.

### 3. Student Registration

1. Open the Student Portal.
2. Allow camera access.
3. Capture a clear photograph of your face.
4. If your face is not registered, the application displays the registration form.
5. Enter your name.
6. Optionally record a short voice sample to enable voice-based attendance.
7. Click Create Account.

Your facial embedding and optional voice embedding are stored in the database for future recognition.

### 4. Student Login

1. Open the Student Portal.
2. Position your face in front of the camera.
3. Capture your photograph.
4. SnapClass identifies your registered face.
5. After successful recognition, the student dashboard opens.

Students do not need to enter a password for FaceID login.

### 5. Enroll in a Subject

Students can enroll using either of the following methods:

**Using a subject code:**

1. Log in to the Student Portal.
2. Click Enroll in Subject.
3. Enter the subject code provided by the teacher.
4. Click Enroll Now.

**Using a QR code:**

1. Scan the QR code shared by the teacher.
2. Open the generated enrollment link.
3. Register or log in using FaceID.
4. Complete the subject enrollment.

## Attendance Methods

### Face Recognition Attendance

1. Log in to the Teacher Portal.
2. Open Take Attendance.
3. Select the subject.
4. Click Add Photos.
5. Add one or more classroom photographs.
6. Click Run Face Analysis.
7. Review the generated attendance results.
8. Click Confirm & Save to store attendance.

The system detects faces in classroom photographs and matches them with registered student profiles.

Students detected in the photographs are marked present, while other enrolled students are marked absent in the generated results.

### Voice Recognition Attendance

1. Log in to the Teacher Portal.
2. Select the subject under Take Attendance.
3. Click Use Voice Attendance.
4. Record students saying a short phrase such as "I am present."
5. Click Analyze Audio.
6. Review the generated attendance results.
7. Click Confirm & Save.

The system compares recorded voices with the voice embeddings of enrolled students.

Note: Students must register their voice during account creation to use voice-based recognition.

## Attendance Records

### Teacher Dashboard

Teachers can:

- Create and manage subjects.
- Share subject codes and QR codes.
- Take attendance using face or voice recognition.
- Review attendance results before saving.
- View previous attendance records.

### Student Dashboard

Students can:

- Enroll in subjects.
- View enrolled subjects.
- Check their attendance records.
- Unenroll from subjects.

## How SnapClass Works

### Facial Recognition Pipeline

1. Capture or upload an image.
2. Detect faces using dlib.
3. Extract 128-dimensional facial embeddings.
4. Identify registered students using a Support Vector Machine (SVM) classifier and embedding comparison.
5. Match recognized students with the selected subject's enrollment list.
6. Generate attendance results.
7. Save confirmed attendance to Supabase.

### Voice Recognition Pipeline

1. Record classroom audio.
2. Preprocess the audio using Librosa.
3. Generate voice embeddings using Resemblyzer.
4. Compare voice embeddings using cosine similarity.
5. Identify matching enrolled students.
6. Generate attendance results.
7. Save confirmed attendance to Supabase.

## System Architecture

```mermaid
flowchart TD
    A[SnapClass Web Application] --> B[Teacher Portal]
    A --> C[Student Portal]

    B --> D[Subject Management]
    B --> E[Attendance Management]

    C --> F[FaceID Registration and Login]
    C --> G[Subject Enrollment]
    C --> H[Attendance Records]

    E --> I[Face Recognition Pipeline]
    E --> J[Voice Recognition Pipeline]

    I --> K[Attendance Results]
    J --> K
    K --> L[Teacher Review and Confirmation]

    D --> M[(Supabase Database)]
    F --> M
    G --> M
    H --> M
    L --> M
```

## Technology Stack

| Category | Technologies |
|---|---|
| Programming Language | Python |
| Frontend | Streamlit, HTML, CSS |
| Face Recognition | dlib, Face Recognition Models |
| Machine Learning | Scikit-learn, SVM |
| Voice Recognition | Resemblyzer, Librosa |
| Data Processing | NumPy, Pandas |
| Image Processing | Pillow |
| Database | Supabase, PostgreSQL |
| Teacher Authentication | Supabase Auth |
| QR Code Generation | Segno |
| Deployment | Streamlit Community Cloud |
| Version Control | Git, GitHub |

## Project Structure

```text
SnapClass/
│
├── app.py
├── requirements.txt
├── README.md
│
├── assets/
│
├── .streamlit/
│   └── config.toml
│
└── src/
    ├── components/
    │   ├── dialog_add_photo.py
    │   ├── dialog_attendance_results.py
    │   ├── dialog_auto_enroll.py
    │   ├── dialog_create_subject.py
    │   ├── dialog_enroll.py
    │   ├── dialog_share_subject.py
    │   ├── dialog_voice_attendance.py
    │   ├── header.py
    │   ├── footer.py
    │   └── subject_card.py
    │
    ├── database/
    │   ├── config.py
    │   └── db.py
    │
    ├── pipelines/
    │   ├── face_pipelines.py
    │   └── voice_pipelines.py
    │
    ├── screens/
    │   ├── home_screen.py
    │   ├── teacher_screen.py
    │   └── student_screen.py
    │
    └── ui/
        ├── base_layout.py
        └── mobile/
            ├── __init__.py
            └── responsive.css
```

## Installation and Local Setup

### 1. Clone the Repository

```bash
git clone https://github.com/arushi-weber/SnapClass.git
cd SnapClass
```

### 2. Create a Virtual Environment

```bash
python -m venv venv
```

Activate the environment on Windows:

```bash
venv\Scripts\activate
```

For macOS or Linux:

```bash
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure Supabase

Create a Supabase project and configure the required database tables, authentication settings and access policies.

Create a file named `.streamlit/secrets.toml`:

```toml
SUPABASE_URL = "your_supabase_project_url"
SUPABASE_KEY = "your_supabase_anon_key"
SUPABASE_SERVICE_KEY = "your_supabase_service_role_key"
```

Keep the service role key private and server-side. Never commit the secrets file or actual credentials to GitHub.

### 5. Run the Application

```bash
streamlit run app.py
```

Open the application in your browser:

```text
http://localhost:8501
```

## Privacy and Limitations

- Camera access is required for facial recognition.
- Microphone access is required for voice enrollment and voice attendance.
- Recognition accuracy may vary depending on lighting, image quality and background noise.
- Teachers should review attendance results before confirming them.
- Facial and voice embeddings are sensitive biometric data and must be handled with appropriate consent and access controls.
- FaceID login is a recognition-based feature and does not provide verified liveness detection.

## Developer

Developed by **Arushi**

- GitHub: [arushi-weber](https://github.com/arushi-weber)
- Live Project: [SnapClass](https://snapclass-arushi-main.streamlit.app/)

---

**SnapClass – Making Attendance Faster Using AI.**
