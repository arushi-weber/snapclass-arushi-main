
import streamlit as st

# NEW: Connect mobile UI
from src.ui.mobile import apply_mobile_ui

from src.screens.home_screen import home_screen
from src.screens.teacher_screen import teacher_screen
from src.screens.student_screen import student_screen


def main():
    st.set_page_config(
        page_title="SnapClass - Making Attendance Faster Using AI",
        page_icon="assets/logo.png",
        layout="wide"
    )

    # NEW: Apply mobile responsive UI
    apply_mobile_ui()

    if 'login_type' not in st.session_state:
        st.session_state['login_type'] = None

    # Check whether a student opened a class joining link
    join_code = st.query_params.get("join-code")

    if join_code and not st.session_state.get("teacher_data"):
        st.session_state['login_type'] = 'student'

    match st.session_state['login_type']:

        case 'teacher':
            teacher_screen()

        case 'student':
            student_screen()

        case None:
            home_screen()


main()
