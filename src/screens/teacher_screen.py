import streamlit as st
from src.ui.base_layout import style_background_dashboard,style_base_layout
from src.components.header import header_dashboard
from src.components.footer import footer_dashboard

from src.database.db import check_teacher_exists,create_teacher,teacher_login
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
    teacher = st.session_state.teacher_data
    st.markdown(f"# Welcome, {teacher['name']}! 🐾")
    c1, c2, c3 = st.columns(3)
    with c1:
        st.metric("Subjects", "5")
    with c2:
        st.metric("Students", "120")
    with c3:
        st.metric("Today's Attendance", "87%")
    st.divider()
    st.subheader("Quick Actions")
    b1, b2, b3 = st.columns(3)
    with b1:
        st.button("📚 Create Subject", use_container_width=True)
    with b2:
        st.button("👨‍🎓 Add Student", use_container_width=True)
    with b3:
        st.button("✅ Take Attendance", use_container_width=True)

def login_teacher(username, password):
    if not username or not password:
        return False
    teacher = teacher_login(username,password)

    if teacher:
        st.session_state.user_role = 'teacher'
        st.session_state.teacher_data = teacher
        st.session_state.is_logged_in = True
        return True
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
                "<h2 style='color:#2D3142;text-align:center; margin-bottom:0;'>Login using Password</h2>",
                unsafe_allow_html=True
            )
        st.space()
        
        teacher_username = st.text_input("Enter username", placeholder='Username')
        teacher_pass = st.text_input("Enter password", type='password',placeholder='Password')
        
        btnc1,btnc2 = st.columns(2)
        with btnc1:
            if st.button("Login", icon=":material/passkey:", shortcut="control+enter", width="stretch"):
                if login_teacher(teacher_username, teacher_pass):
                    st.toast("Welcome back!", icon="🐾")
                    import time
                    time.sleep(2)
                    st.rerun()
                else:
                    st.error("Invalid username and Password")

        with btnc2:
            if st.button("Register Instead",type='primary', icon=":material/passkey:", width="stretch"):
                st.session_state.teacher_login_type = "register"
                st.rerun()
        footer_dashboard()
        
def register_teacher(teacher_username, teacher_name, teacher_pass, teacher_pass_confirm):
    if not teacher_username or not teacher_name or not teacher_pass:
        return False,"All Field are required!"
    if check_teacher_exists(teacher_username):
        return False, "Username already taken"
    if teacher_pass != teacher_pass_confirm:
        return False, "Password doesn't match"

    try:
        create_teacher(teacher_username, teacher_pass, teacher_name)
        return True,"Successfully Created! Login Now"
    except Exception as e:
        return False,"Unexcepted error"

def teacher_screen_register():
    c1, c2 = st.columns(2, vertical_alignment='center', gap='xxlarge')

    with c1:
        header_dashboard()

    with c2:
        st.button("Go Back to Home",type='secondary',key='registerbackbtn',shortcut='control+backspace')

    st.markdown(
        "<h2 style='color:#2D3142;text-align:center;'>Teacher Registration</h2>",
        unsafe_allow_html=True
    )

    st.space()

    teacher_username = st.text_input("Enter username", placeholder="e.g. aditya")
    teacher_name = st.text_input("Enter name", placeholder="Full Name")
    teacher_pass = st.text_input("Enter password", type="password", placeholder="Enter your password")
    teacher_pass_confirm = st.text_input("Confirm password", type="password", placeholder="Confirm your password")

    btnc1, btnc2 = st.columns(2)

    with btnc1:
        if st.button("Register",icon=":material/person_add:",width="stretch"):
            success, message = register_teacher(teacher_username, teacher_name, teacher_pass, teacher_pass_confirm)
            if success:
                st.success(message)
                import time
                time.sleep(2)
                st.session_state.teacher_login_type = "login"
                st.rerun()
            else:
                st.error(message)

    with btnc2:
        if st.button("Login Instead",type="primary",icon=":material/login:",width="stretch"):
            st.session_state.teacher_login_type = "login"
            st.rerun()

    footer_dashboard()
