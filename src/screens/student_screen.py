
import streamlit as st

from src.ui.base_layout import style_background_dashboard, style_base_layout

from src.components.header import header_dashboard
from src.components.footer import footer_dashboard
from PIL import Image
import numpy as np

from src.pipelines.face_pipelines import predict_attendance, get_face_embeddings, train_classifier
from src.pipelines.voice_pipelines import get_voice_embedding
from src.database.db import get_all_students, create_student, get_student_subjects, get_student_attendance, unenroll_student_to_subject
import time

# ADDED IMPORTS
from src.components.dialog_enroll import enroll_dialog
from src.components.subject_card import subject_card

from src.components.dialog_auto_enroll import auto_enroll_dialog


def student_dashboard():

    # ADDED: Complete student dashboard
    student_data = st.session_state.student_data
    student_id = student_data['student_id']

    c1, c2 = st.columns(2, vertical_alignment='center', gap='xxlarge')

    with c1:
        header_dashboard()

    with c2:
        st.subheader(f"Welcome, {student_data['name']}")

        if st.button("Logout", type='secondary', key='loginbackbtn', shortcut="control+backspace"):
            st.session_state['is_logged_in'] = False
            del st.session_state.student_data
            st.rerun()

    st.space()

    c1, c2 = st.columns(2, vertical_alignment='center')

    with c1:
        st.header('Your Enrolled Subjects')

    with c2:
        join_code = st.query_params.get("join-code")

        if st.button('Enroll in Subject', type='primary', width='stretch', icon=':material/add:'):
            if join_code:
                auto_enroll_dialog(join_code)
            else:
                enroll_dialog()

        elif join_code:
            auto_enroll_dialog(join_code)

    st.divider()

    with st.spinner('Loading your enrolled subjects...'):
        subjects = get_student_subjects(student_id)
        logs = get_student_attendance(student_id)

    # Calculate attendance statistics
    stats_map = {}

    for log in logs:
        sid = log['subject_id']

        if sid not in stats_map:
            stats_map[sid] = {"total": 0, "attended": 0}

        stats_map[sid]['total'] += 1

        if log.get('is_present'):
            stats_map[sid]['attended'] += 1

    # Display a message if no subjects are enrolled
    if not subjects:
        st.info("You haven't enrolled in any subjects yet. Click 'Enroll in Subject' to get started.")

    cols = st.columns(2)

    for i, sub_node in enumerate(subjects):
        sub = sub_node['subjects']
        sid = sub['subject_id']

        stats = stats_map.get(sid, {"total": 0, "attended": 0})

        # ADDED: Unenroll functionality
        def unenroll_button():
            if st.button(
                "Unenroll from this course",
                type='tertiary',
                width='stretch',
                icon=':material/delete_forever:',
                key=f"unenroll_{sid}"
            ):
                unenroll_student_to_subject(student_id, sid)
                st.toast(f"Unenrolled from {sub['name']} successfully!")
                st.rerun()

        with cols[i % 2]:

            subject_card(
                name=sub['name'],
                code=sub['subject_code'],
                section=sub['section'],
                stats=[
                    ('📅', 'Total', stats['total']),
                    ('✅', 'Attended', stats['attended']),
                ],
                footer_callback=unenroll_button
            )

    footer_dashboard()


def student_screen():

    style_background_dashboard()
    style_base_layout()

    if "student_data" in st.session_state:
        student_dashboard()
        return

    c1, c2 = st.columns(2, vertical_alignment='center', gap='xxlarge')

    with c1:
        header_dashboard()

    with c2:
        if st.button(
            "Go back to Home",
            type='secondary',
            key='loginbackbtn',
            shortcut="control+backspace"
        ):
            st.session_state['login_type'] = None
            st.rerun()

    # FaceID heading follows the central dark theme
    st.markdown(
        """<h2 style="text-align:center;">Login using FaceID</h2>""",
        unsafe_allow_html=True
    )

    st.space()
    st.space()

    show_registration = False

    photo_source = st.camera_input("Position your face in the center")

    if photo_source:
        img = np.array(Image.open(photo_source))

        with st.spinner('AI is scanning..'):

            # Predict attendance from the uploaded image
            detected, all_ids, num_faces = predict_attendance(img)

            # No face detected in the image
            if num_faces == 0:
                st.warning('Face not found!')

            # More than one face detected
            elif num_faces > 1:
                st.warning('Multiple faces found')

            else:

                # Exactly one face detected
                if detected:

                    # Get the detected student ID
                    student_id = list(detected.keys())[0]

                    # Fetch all students from database
                    all_students = get_all_students()

                    # Find the student whose student_id matches the detected ID
                    student = next(
                        (s for s in all_students if s['student_id'] == student_id), None)

                    # If student record is found
                    if student:

                        # Mark user as logged in
                        st.session_state.is_logged_in = True

                        # Set user role as student
                        st.session_state.user_role = 'student'

                        # Store complete student data in session
                        st.session_state.student_data = student

                        # Display welcome message with student's name
                        st.toast(f'Welcome Back {student["name"]}!')

                        # Pause briefly so user can see the message
                        time.sleep(1)

                        # Refresh the Streamlit app
                        st.rerun()

                else:
                    st.info("Face not recognized! You might be a new student.")
                    show_registration = True

    if show_registration:
        with st.container(border=True):

            st.header('Register New Profile')

            new_name = st.text_input(
                "Enter your name",
                placeholder='E.g. Aditya Banyal'
            )

            st.subheader('Optional: Voice Enrollment')

            st.info("Enroll your voice to enable voice-based attendance.")

            audio_data = None

            try:

                # Record voice sample from microphone
                audio_data = st.audio_input(
                    'Record a short phrase like I am present, My name is Aditya'
                )

            except Exception:

                # Show error if audio recording fails
                st.error('Audio Data failed!')

            # Create account button
            if st.button('Create Account', type='primary'):

                # Ensure name field is not empty
                if new_name:

                    with st.spinner('Creating profile..'):

                        # Convert uploaded image to NumPy array
                        img = np.array(Image.open(photo_source))

                        # Generate face embeddings from image
                        encodings = get_face_embeddings(img)

                        # If at least one face embedding is generated
                        if encodings:

                            # Convert first embedding to list for storage
                            face_emb = encodings[0].tolist()

                            # Default voice embedding
                            voice_emb = None

                            # If user recorded audio,
                            # generate voice embedding
                            if audio_data:
                                voice_emb = get_voice_embedding(audio_data.read())

                            # Create student record in database
                            response_data = create_student(
                                new_name,
                                face_embedding=face_emb,
                                voice_embedding=voice_emb
                            )

                            # If student was created successfully
                            if response_data:

                                # Retrain SVM classifier with new student data
                                train_classifier()

                                # Log student into the application
                                st.session_state.is_logged_in = True

                                # Set current user role
                                st.session_state.user_role = 'student'

                                # Store student data in session
                                st.session_state.student_data = response_data[0]

                                # Show welcome message
                                st.toast(f'Welcome Back {new_name}')

                                # Small delay so toast is visible
                                time.sleep(1)

                                # Refresh the Streamlit app
                                st.rerun()

                        else:
                            st.error("Couldn't capture your facial features for registration")

                else:
                    # Warn user if name field is empty
                    st.warning('Please enter your name!')

    footer_dashboard()
