
from src.database.config import supabase
import bcrypt
import streamlit as st
from src.database.config import get_server_client

# Convert a normal password into a secure hashed password
def hash_pass(pwd):
    return bcrypt.hashpw(pwd.encode(), bcrypt.gensalt()).decode()


# ---------------- OLD AUTHENTICATION CODE ----------------
# Kept as backup


# # Check whether entered password matches stored hashed password
# def check_pass(pwd, hashed):
#     return bcrypt.checkpw(pwd.encode(), hashed.encode())


# # Check if a teacher username already exists
# def check_teacher_exists(username):
#     response = supabase.table("teachers").select("username").eq("username", username).execute()
#     return len(response.data) > 0


# # Create/Register a new teacher
# def create_teacher(username, password, name):
#     data = {"username": username, "password": hash_pass(password), "name": name}
#     response = supabase.table("teachers").insert(data).execute()
#     return response.data


# # Login teacher using username and password
# def teacher_login(username, password):
#     response = supabase.table("teachers").select("*").eq("username", username).execute()

#     if response.data:
#         teacher = response.data[0]

#         if check_pass(password, teacher["password"]):
#             return teacher

#     return None


# ---------------- NEW SUPABASE AUTHENTICATION ----------------


# Create/Register a new teacher using Supabase Auth
def create_teacher(email, username, password, name):
    response = supabase.auth.sign_up({
        "email": email,
        "password": password,
        "options": {
            "data": {
                "username": username,
                "name": name
            }
        }
    })

    # Save the session if email confirmation is disabled
    if response.session:
        st.session_state["teacher_access_token"] = response.session.access_token
        st.session_state["teacher_refresh_token"] = response.session.refresh_token

    return response


# Login teacher using email and password
def teacher_login(email, password):
    response = supabase.auth.sign_in_with_password({
        "email": email,
        "password": password
    })

    if response.session:
        st.session_state["teacher_access_token"] = response.session.access_token
        st.session_state["teacher_refresh_token"] = response.session.refresh_token

        # Get the teacher profile linked to this Auth account
        teacher = supabase.table("teachers").select("*").eq(
            "auth_user_id", response.user.id
        ).execute()

        if teacher.data:
            return teacher.data[0]

        # Clear the session if the teacher profile does not exist
        teacher_logout()

    return None


# Restore the logged-in teacher's Supabase session
def restore_teacher_session():
    access_token = st.session_state.get("teacher_access_token")
    refresh_token = st.session_state.get("teacher_refresh_token")

    if access_token and refresh_token:
        response = supabase.auth.set_session(
            access_token,
            refresh_token
        )

        if response.session:
            st.session_state["teacher_access_token"] = response.session.access_token
            st.session_state["teacher_refresh_token"] = response.session.refresh_token
            return True

    return False


# Logout teacher from Supabase Auth
def teacher_logout():
    try:
        supabase.auth.sign_out()
    finally:
        st.session_state.pop("teacher_access_token", None)
        st.session_state.pop("teacher_refresh_token", None)



# ---------------- STUDENT FUNCTIONS ----------------


# Validate the logged-in student
def validate_student(student_id):
    student = st.session_state.get("student_data")

    if (
        st.session_state.get("user_role") != "student"
        or not st.session_state.get("is_logged_in")
        or not student
        or student["student_id"] != student_id
    ):
        raise PermissionError("Student authentication required")


# Fetch students for server-side face recognition
def get_all_students():
    response = get_server_client().table("students").select("*").execute()
    return response.data


def create_student(new_name, face_embedding=None, voice_embedding=None):

    if st.session_state.get("login_type") != "student":
        raise PermissionError("Student registration required")

    data = {
        "name": new_name,
        "face_embedding": face_embedding,
        "voice_embedding": voice_embedding
    }

    response = get_server_client().table("students").insert(data).execute()

    return response.data


# ---------------- SUBJECT FUNCTIONS ----------------


def create_subject(subject_code, name, section, teacher_id):
    data = {
        "subject_code": subject_code,
        "name": name,
        "section": section,
        "teacher_id": teacher_id
    }

    response = supabase.table("subjects").insert(data).execute()
    return response.data


def get_teacher_subjects(teacher_id):
    response = supabase.table("subjects").select(
        "*, subject_students(count), attendance_logs(timestamp)"
    ).eq("teacher_id", teacher_id).execute()

    subjects = response.data

    for sub in subjects:
        sub["total_students"] = (
            sub.get("subject_students", [{}])[0].get("count", 0)
            if sub.get("subject_students") else 0
        )

        attendance = sub.get("attendance_logs", [])

        unique_sessions = len(
            set(log["timestamp"] for log in attendance)
        )

        sub["total_classes"] = unique_sessions

        sub.pop("subject_students", None)
        sub.pop("attendance_logs", None)

    return subjects


# Find a subject using its enrollment code
def find_subject_by_code(subject_code):
    student = st.session_state.get("student_data")

    if not student:
        raise PermissionError("Student login required")

    validate_student(student["student_id"])

    response = get_server_client().table("subjects").select(
        "subject_id, name, subject_code"
    ).eq("subject_code", subject_code.strip()).execute()

    return response.data[0] if response.data else None


# Check whether a student is already enrolled
def check_student_enrollment(student_id, subject_id):
    validate_student(student_id)

    response = get_server_client().table("subject_students").select(
        "student_id"
    ).eq("student_id", student_id).eq(
        "subject_id", subject_id
    ).execute()

    return bool(response.data)


# ---------------- ENROLLMENT FUNCTIONS ----------------


def enroll_student_to_subject(student_id, subject_id):
    validate_student(student_id)

    if check_student_enrollment(student_id, subject_id):
        return []

    data = {
        "student_id": student_id,
        "subject_id": subject_id
    }

    response = get_server_client().table(
        "subject_students"
    ).insert(data).execute()

    return response.data


def unenroll_student_to_subject(student_id, subject_id):
    validate_student(student_id)

    response = get_server_client().table(
        "subject_students"
    ).delete().eq(
        "student_id", student_id
    ).eq(
        "subject_id", subject_id
    ).execute()

    return response.data


def get_student_subjects(student_id):
    validate_student(student_id)

    response = get_server_client().table(
        "subject_students"
    ).select(
        "*, subjects(*)"
    ).eq("student_id", student_id).execute()

    return response.data


# ---------------- ATTENDANCE FUNCTIONS ----------------


def get_student_attendance(student_id):
    validate_student(student_id)

    response = get_server_client().table(
        "attendance_logs"
    ).select(
        "*, subjects(*)"
    ).eq("student_id", student_id).execute()

    return response.data


def create_attendance(logs):
    response = supabase.table(
        "attendance_logs"
    ).insert(logs).execute()

    return response.data


def get_attendance_for_teacher(teacher_id):
    response = supabase.table(
        "attendance_logs"
    ).select(
        "*, subjects!inner(*)"
    ).eq("subjects.teacher_id", teacher_id).execute()

    return response.data
