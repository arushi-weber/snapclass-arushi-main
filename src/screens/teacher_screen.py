
import streamlit as st
from html import escape
from src.ui.base_layout import style_background_dashboard,style_base_layout
from src.components.header import header_dashboard
from src.components.footer import footer_dashboard

from src.database.db import create_teacher,teacher_login,teacher_logout
from src.components.subject_card import subject_card
from src.database.db import get_teacher_subjects, get_attendance_for_teacher
from src.components.dialog_create_subject import create_subject_dialog
from src.components.dialog_share_subject import share_subject_dialog
from src.components.dialog_add_photo import add_photos_dialog
from src.pipelines.face_pipelines import predict_attendance
from src.components.dialog_attendance_results import attendance_result_dialog
from src.components.dialog_voice_attendance import voice_attendance_dialog
from src.database.config import supabase
import numpy as np
from datetime import datetime
import pandas as pd


def teacher_screen():
    style_background_dashboard()
    style_base_layout()
    
    if "teacher_data" in st.session_state:
        teacher_dashboard()
    elif 'teacher_login_type' not in st.session_state or st.session_state.teacher_login_type == "login":
        teacher_screen_login()
    elif st.session_state.teacher_login_type == "register":
        teacher_screen_register()

    

def teacher_dashboard():

    teacher_data = st.session_state.teacher_data
    teacher_id = teacher_data['teacher_id']
    teacher_name = escape(str(teacher_data['name']))

    # ================= HEADER =================

    c1, c2 = st.columns(
        [3, 1],
        vertical_alignment='center'
    )

    with c1:
        header_dashboard()

    with c2:
        if st.button(
            "Logout",
            type='secondary',
            key='loginbackbtn',
            shortcut="control+backspace",
            width='stretch',
            icon=':material/logout:'
        ):
            teacher_logout()
            st.session_state['is_logged_in'] = False
            del st.session_state.teacher_data
            st.rerun()

    # ================= WELCOME SECTION =================

    st.markdown(f"""
<div style="
    background:linear-gradient(110deg,#EEF2FF,#F5F3FF);
    border:1px solid #C7D2FE;
    border-radius:18px;
    padding:30px;
    margin:20px 0;
">
<div style="
    color:#4F46E5;
    font-size:12px;
    font-weight:700;
    letter-spacing:2px;
">
    TEACHER WORKSPACE
</div>
<div style="
    color:#0F172A;
    font-size:30px;
    font-weight:700;
    margin-top:10px;
">
    Welcome back, {teacher_name}
</div>
<div style="
    color:#64748B;
    font-size:15px;
    margin-top:8px;
">
    Manage your classes and simplify everyday attendance.
</div>
</div>
""", unsafe_allow_html=True)

    # ================= DASHBOARD STATISTICS =================

    subjects = get_teacher_subjects(teacher_id)

    total_subjects = len(subjects)

    total_students = sum(
        sub.get('total_students', 0)
        for sub in subjects
    )

    total_classes = sum(
        sub.get('total_classes', 0)
        for sub in subjects
    )

    dashboard_stats = [
        ("Total Subjects", total_subjects),
        ("Total Enrollments", total_students),
        ("Classes Conducted", total_classes)
    ]

    cols = st.columns(3)

    for col, (label, value) in zip(cols, dashboard_stats):

        with col:
            st.markdown(f"""
<div style="
    background:#FFFFFF;
    border:1px solid #E2E8F0;
    border-radius:15px;
    padding:24px;
    min-height:120px;
    box-shadow:0 4px 12px rgba(15,23,42,0.04);
">
<div style="
    color:#64748B;
    font-size:14px;
    font-weight:500;
">
    {label}
</div>
<div style="
    color:#4F46E5;
    font-size:36px;
    font-weight:700;
    margin-top:10px;
">
    {value}
</div>
</div>
""", unsafe_allow_html=True)

    st.space()

    # ================= NAVIGATION =================

    if "current_teacher_tab" not in st.session_state:
        st.session_state.current_teacher_tab = 'take_attendance'

    tabs = [
        (
            "Take Attendance",
            "take_attendance",
            ":material/how_to_reg:"
        ),
        (
            "Manage Subjects",
            "manage_subjects",
            ":material/book_ribbon:"
        ),
        (
            "Attendance Records",
            "attendance_records",
            ":material/cards_stack:"
        )
    ]

    tab_cols = st.columns(3)

    for col, (label, tab_key, icon) in zip(tab_cols, tabs):

        with col:

            button_type = (
                "primary"
                if st.session_state.current_teacher_tab == tab_key
                else "secondary"
            )

            if st.button(
                label,
                type=button_type,
                width='stretch',
                icon=icon,
                key=f"teacher_nav_{tab_key}"
            ):
                st.session_state.current_teacher_tab = tab_key
                st.rerun()

    st.divider()

    # ================= ATTENDANCE =================

    if st.session_state.current_teacher_tab == "take_attendance":

        st.caption(
            "Mark classroom attendance using AI-powered "
            "face and voice recognition."
        )

        teacher_tab_attendance()

    # ================= SUBJECT MANAGEMENT =================

    elif st.session_state.current_teacher_tab == "manage_subjects":

        st.caption(
            "Create subjects, manage classes and share "
            "enrollment codes with students."
        )

        teacher_tab_manage_subjects()

    # ================= ATTENDANCE HISTORY =================

    elif st.session_state.current_teacher_tab == "attendance_records":

        st.caption(
            "View and monitor your previous attendance sessions."
        )

        teacher_tab_attendance_records()

    footer_dashboard()



def teacher_tab_attendance():
    teacher_id = st.session_state.teacher_data['teacher_id']
    st.header('Take AI Attendance')

    if 'attendance_images' not in st.session_state:
        st.session_state.attendance_images = []

    subjects = get_teacher_subjects(teacher_id)
    if not subjects:
        st.warning('You havent created any subjects yet! Please create one to begin!')
        return

    subject_options = {
        f"{subject['name']} - {subject['subject_code']}": subject['subject_id']
        for subject in subjects
    }

    col1, col2 = st.columns([3, 1], vertical_alignment='bottom')
    with col1:
        selected_subject_label = st.selectbox(
            'Select Subject', options=list(subject_options.keys())
        )
    with col2:
        if st.button('Add Photos', type='primary', icon=':material/photo_prints:', width='stretch'):
            add_photos_dialog()

    selected_subject_id = subject_options[selected_subject_label]
    st.divider()

    if st.session_state.attendance_images:
        st.header('Added Photos')
        gallery_cols = st.columns(4)
        for idx, img in enumerate(st.session_state.attendance_images):
            with gallery_cols[idx % 4]:
                st.image(img, width='stretch', caption=f'Photo {idx + 1}')

    has_photos = bool(st.session_state.attendance_images)
    c1, c2, c3 = st.columns(3)

    with c1:
        if st.button(
            'Clear all photos', width='stretch', type='tertiary',
            icon=':material/delete:', disabled=not has_photos
        ):
            st.session_state.attendance_images = []
            st.rerun()

    with c2:
        if st.button(
            'Run Face Analysis', width='stretch', type='secondary',
            icon=':material/analytics:', disabled=not has_photos
        ):
            with st.spinner('Deep scanning classroom photos...'):
                all_detected_ids = {}
                for idx, img in enumerate(st.session_state.attendance_images):
                    img_np = np.array(img.convert('RGB'))
                    detected, _, _ = predict_attendance(img_np)
                    if detected:
                        for sid in detected.keys():
                            student_id = int(sid)
                            all_detected_ids.setdefault(student_id, []).append(
                                f'Photo {idx + 1}'
                            )

                enrolled_res = (
                    supabase.table('subject_students')
                    .select('*, students(*)')
                    .eq('subject_id', selected_subject_id)
                    .execute()
                )
                enrolled_students = enrolled_res.data

                if not enrolled_students:
                    st.warning('No students enrolled in this course')
                else:
                    results, attendance_to_log = [], []
                    current_timestamp = datetime.now().strftime('%Y-%m-%dT%H:%M:%S')

                    for node in enrolled_students:
                        student = node['students']
                        sources = all_detected_ids.get(int(student['student_id']), [])
                        is_present = len(sources) > 0
                        results.append({
                            'Name': student['name'],
                            'ID': student['student_id'],
                            'Source': ', '.join(sources) if is_present else '-',
                            'Status': '✅ Present' if is_present else '❌ Absent'
                        })
                        attendance_to_log.append({
                            'student_id': student['student_id'],
                            'subject_id': selected_subject_id,
                            'timestamp': current_timestamp,
                            'is_present': bool(is_present)
                        })

                    attendance_result_dialog(pd.DataFrame(results), attendance_to_log)

    with c3:
        if st.button(
            'Use Voice Attendance', type='primary', width='stretch',
            icon=':material/mic:'
        ):
            voice_attendance_dialog(selected_subject_id)


def teacher_tab_manage_subjects():
    teacher_id = st.session_state.teacher_data['teacher_id']
    col1, col2 = st.columns(2)
    with col1:
        st.header('Manage Subjects', width='stretch')
    with col2:
        if st.button('Create New Subject', width='stretch'):
            create_subject_dialog(teacher_id)

    subjects = get_teacher_subjects(teacher_id)
    if subjects:
        for sub in subjects:
            stats = [
                ('🫂', 'Students', sub['total_students']),
                ('🕰️', 'Classes', sub['total_classes']),
            ]

            def share_btn(subject=sub):
                if st.button(
                    f"Share Code: {subject['name']}",
                    key=f"share_{subject['subject_code']}",
                    icon=':material/share:'
                ):
                    share_subject_dialog(subject['name'], subject['subject_code'])
                st.space()

            subject_card(
                name=sub['name'],
                code=sub['subject_code'],
                section=sub['section'],
                stats=stats,
                footer_callback=share_btn
            )
    else:
        st.info('NO SUBJECTS FOUND. CREATE ONE ABOVE')


def teacher_tab_attendance_records():
    st.header('Attendance Records')
    teacher_id = st.session_state.teacher_data['teacher_id']
    records = get_attendance_for_teacher(teacher_id)

    if not records:
        st.info('No attendance records found.')
        return

    data = []
    for record in records:
        timestamp = record.get('timestamp')
        data.append({
            'ts_group': timestamp.split('.')[0] if timestamp else None,
            'Time': datetime.fromisoformat(timestamp).strftime('%Y-%m-%d %I:%M %p') if timestamp else "N'A",
            'Subject': record['subjects']['name'],
            'Subject Code': record['subjects']['subject_code'],
            'is_present': bool(record.get('is_present', False))
        })

    df = pd.DataFrame(data)
    summary = (
        df.groupby(['ts_group', 'Time', 'Subject', 'Subject Code'])
        .agg(
            Present_Count=('is_present', 'sum'),
            Total_Count=('is_present', 'count')
        )
        .reset_index()
    )
    summary['Attendance Stats'] = (
        '✅ ' + summary['Present_Count'].astype(str) + ' / '
        + summary['Total_Count'].astype(str) + ' Students'
    )
    display_df = (
        summary.sort_values(by='ts_group', ascending=False)
        [['Time', 'Subject', 'Subject Code', 'Attendance Stats']]
    )
    st.dataframe(display_df, width='stretch', hide_index=True)


# Login teacher using Supabase Auth email and password
def login_teacher(email, password):
    if not email or not password:
        return False

    try:
        teacher = teacher_login(email, password)

        if teacher:
            st.session_state.user_role = 'teacher'
            st.session_state.teacher_data = teacher
            st.session_state.is_logged_in = True
            return True

    except Exception as e:
        st.error(f"Authentication error: {str(e)}")
        return False

    return False


def teacher_screen_login():
        c1,c2 = st.columns(2,vertical_alignment='center',gap ='xxlarge')
        with c1 :
            header_dashboard()
        with c2:
            if st.button("Go Back to Home",type='secondary',key='loginbackbtn',shortcut='control+backspace'):
                st.session_state['login_type'] = None
                st.rerun()

        st.markdown(
                "<h2 style='color:#2D3142;text-align:center; margin-bottom:0;'>Login using Email</h2>",
                unsafe_allow_html=True
            )
        st.space()
        
        teacher_email = st.text_input("Enter email", placeholder='Email address')
        teacher_pass = st.text_input("Enter password", type='password',placeholder='Password')
        
        btnc1,btnc2 = st.columns(2)
        with btnc1:
            if st.button("Login", icon=":material/passkey:", shortcut="control+enter", width="stretch"):
                if login_teacher(teacher_email, teacher_pass):
                    st.toast("Welcome back!", icon="🐾")
                    import time
                    time.sleep(2)
                    st.rerun()
                else:
                    st.error("Login failed. Check your email and password, and make sure your email is verified.")

        with btnc2:
            if st.button("Register Instead",type='primary', icon=":material/passkey:", width="stretch"):
                st.session_state.teacher_login_type = "register"
                st.rerun()
        footer_dashboard()
        

# Register teacher using Supabase Auth
def register_teacher(teacher_email, teacher_username, teacher_name, teacher_pass, teacher_pass_confirm):
    if not teacher_email or not teacher_username or not teacher_name or not teacher_pass or not teacher_pass_confirm:
        return False, "All fields are required!"

    if teacher_pass != teacher_pass_confirm:
        return False, "Passwords do not match."

    try:
        response = create_teacher(
            teacher_email,
            teacher_username,
            teacher_pass,
            teacher_name
        )

        if response.user:
            if response.session:
                return True, "Successfully registered! You can now log in."

            return True, "Registration successful! Please check your email and verify your account before logging in."

        return False, "Registration could not be completed. Please try again."

    except Exception as e:
        return False, f"Registration failed: {str(e)}"


def teacher_screen_register():
    c1, c2 = st.columns(2, vertical_alignment='center', gap='xxlarge')

    with c1:
        header_dashboard()

    with c2:
        if st.button("Go Back to Home",type='secondary',key='registerbackbtn',shortcut='control+backspace'):
            st.session_state['login_type'] = None
            st.rerun()

    st.markdown(
        "<h2 style='color:#2D3142;text-align:center;'>Teacher Registration</h2>",
        unsafe_allow_html=True
    )

    st.space()

    teacher_email = st.text_input("Enter email", placeholder="Enter your email address")
    teacher_username = st.text_input("Enter username", placeholder="e.g. aditya")
    teacher_name = st.text_input("Enter name", placeholder="Full Name")
    teacher_pass = st.text_input("Enter password", type="password", placeholder="Enter your password")
    teacher_pass_confirm = st.text_input("Confirm password", type="password", placeholder="Confirm your password")

    btnc1, btnc2 = st.columns(2)

    with btnc1:
        if st.button("Register",icon=":material/person_add:",width="stretch"):
            success, message = register_teacher(
                teacher_email,
                teacher_username,
                teacher_name,
                teacher_pass,
                teacher_pass_confirm
            )
            if success:
                st.success(message)
                st.session_state.teacher_login_type = "login"
            else:
                st.error(message)

    with btnc2:
        if st.button("Login Instead",type="primary",icon=":material/login:",width="stretch"):
            st.session_state.teacher_login_type = "login"
            st.rerun()

    footer_dashboard()
