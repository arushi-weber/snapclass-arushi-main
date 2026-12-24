
import streamlit as st

from src.database.db import (
    enroll_student_to_subject,
    find_subject_by_code,
    check_student_enrollment
)

import time


@st.dialog("Enroll in Subject")
def enroll_dialog():
    st.write(
        "Enter the subject code provided by your teacher to enroll"
    )

    join_code = st.text_input(
        "Subject Code",
        placeholder="Eg. CS101"
    )

    if st.button(
        "Enroll now",
        type="primary",
        width="stretch"
    ):

        if not join_code.strip():
            st.warning("Please enter a subject code")
            return

        try:
            subject = find_subject_by_code(join_code)

            if not subject:
                st.error("Subject code not found!")
                return

            student_id = st.session_state.student_data["student_id"]
            subject_id = subject["subject_id"]

            if check_student_enrollment(student_id, subject_id):
                st.warning("You are already enrolled in this subject")
                return

            enroll_student_to_subject(student_id, subject_id)

            st.success("Successfully enrolled!")
            time.sleep(1)
            st.rerun()

        except Exception as e:
            st.error(f"Enrollment failed: {str(e)}")
