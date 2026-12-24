
import streamlit as st
from src.components.header import header_home
from src.components.footer import footer_home
from src.ui.base_layout import style_base_layout, style_background_home


def home_screen():

    style_background_home()
    style_base_layout()

    # ==========================================
    # HOMEPAGE CSS
    # ==========================================

    st.html("""
    <style>

        html {
            scroll-behavior: smooth;
        }

        .hero {
            background: linear-gradient(
                135deg, #EEF2FF, #F5F3FF, #FFFFFF
            );
            border: 1px solid #E0E7FF;
            border-radius: 24px;
            padding: 55px 40px;
            margin-top: 25px;
            margin-bottom: 40px;
        }

        .hero-title {
            font-size: clamp(34px, 5vw, 60px);
            line-height: 1.12;
            font-weight: 750;
            color: #0F172A;
            letter-spacing: -2px;
        }

        .hero-description {
            font-size: 18px;
            color: #475569;
            line-height: 1.8;
            margin-top: 20px;
            max-width: 650px;
        }

        .hero-tag {
            display: inline-block;
            background: #E0E7FF;
            color: #4338CA;
            padding: 8px 16px;
            border-radius: 30px;
            font-size: 12px;
            font-weight: 600;
            letter-spacing: 1px;
            margin-bottom: 20px;
        }

        .section-heading {
            text-align: center;
            font-size: 34px;
            font-weight: 700;
            color: #0F172A;
            line-height: 1.3;
            margin-top: 65px;
            margin-bottom: 12px;
        }

        .section-description {
            text-align: center;
            color: #64748B;
            font-size: 16px;
            line-height: 1.7;
            margin-bottom: 35px;
        }

        .portal-title {
            font-size: 27px;
            font-weight: 650;
            color: #0F172A;
        }

        .portal-description {
            color: #64748B;
            font-size: 16px;
            line-height: 1.7;
            min-height: 60px;
        }

        .feature-card {
            min-height: 235px;
            padding: 28px;
            border-radius: 18px;
            border: 1px solid #E2E8F0;
            transition: transform 0.25s ease,
                        box-shadow 0.25s ease;
        }

        .feature-card:hover {
            transform: translateY(-7px);
            box-shadow: 0 12px 25px #0F172A12;
        }

        .feature-title {
            font-size: 21px;
            font-weight: 650;
            color: #0F172A;
            margin-top: 18px;
            margin-bottom: 10px;
        }

        .feature-description {
            font-size: 15px;
            color: #475569;
            line-height: 1.7;
        }

        .step-card {
            background: #F8FAFC;
            border: 1px solid #E2E8F0;
            border-radius: 18px;
            padding: 28px;
            min-height: 210px;
        }

        .step-number {
            font-size: 38px;
            font-weight: 700;
            color: #4F46E5;
        }

        .about-section {
            background: #EEF2FF;
            padding: 45px;
            border-radius: 22px;
            margin-top: 55px;
        }

        .cta-section {
            background: linear-gradient(
                135deg, #4338CA, #6366F1
            );
            border-radius: 22px;
            padding: 50px 25px;
            text-align: center;
            margin-top: 60px;
        }

        .cta-button {
            display: inline-block;
            background: #FFFFFF;
            color: #4338CA !important;
            padding: 14px 28px;
            border-radius: 10px;
            text-decoration: none !important;
            font-weight: 600;
            margin-top: 20px;
        }

        @media (max-width: 768px) {

            .hero {
                padding: 28px 20px;
            }

            .section-heading {
                font-size: 26px;
            }

            .about-section {
                padding: 25px;
            }
        }

    </style>
    """)

    # ==========================================
    # NAVIGATION BAR
    # ==========================================

    st.html('<div id="home"></div>')

    header_home()

    # ==========================================
    # HERO SECTION
    # ==========================================

    st.html("""
        <div class="hero">

            <div class="hero-tag">
                THE FUTURE OF CLASSROOM ATTENDANCE
            </div>

            <div class="hero-title">
                Smarter attendance.<br>
                <span style="color:#4F46E5;">
                    Better classrooms.
                </span>
            </div>

            <div class="hero-description">
                Transform everyday classroom attendance
                with AI-powered face recognition,
                voice recognition and seamless student
                enrollment.
                <br><br>
                Less paperwork. More learning.
            </div>

            <div style="
                display:flex;
                flex-wrap:wrap;
                gap:15px;
                margin-top:30px;
            ">

                <a href="#portals" style="
                    background:#4F46E5;
                    color:white;
                    padding:14px 25px;
                    border-radius:10px;
                    text-decoration:none;
                    font-weight:600;
                ">
                    Get Started
                </a>

                <a href="#features" style="
                    background:white;
                    color:#4F46E5;
                    padding:14px 25px;
                    border:1px solid #C7D2FE;
                    border-radius:10px;
                    text-decoration:none;
                    font-weight:600;
                ">
                    Explore Features
                </a>

            </div>

        </div>
    """)

    # ==========================================
    # ATTENDANCE DASHBOARD PREVIEW
    # ==========================================

    st.html("""
        <div style="
            border:1px solid #E2E8F0;
            border-radius:20px;
            padding:30px;
            background:#FFFFFF;
            box-shadow:0 10px 35px #0F172A08;
        ">

            <div style="
                display:flex;
                justify-content:space-between;
                align-items:center;
                flex-wrap:wrap;
                gap:15px;
                margin-bottom:25px;
            ">
                <div>
                    <div style="font-size:23px;font-weight:650;color:#0F172A;">
                        Classroom Overview
                    </div>
                    <div style="color:#64748B;font-size:14px;">
                        Sample attendance dashboard
                    </div>
                </div>

                <div style="
                    background:#DCFCE7;
                    color:#166534;
                    border-radius:30px;
                    padding:8px 16px;
                    font-size:13px;
                ">
                    Attendance Completed
                </div>
            </div>

            <div style="
                display:grid;
                grid-template-columns:repeat(auto-fit,minmax(130px,1fr));
                gap:15px;
            ">

                <div style="background:#EEF2FF;padding:22px;border-radius:12px;">
                    <div style="color:#475569;">Total Students</div>
                    <div style="font-size:32px;color:#4338CA;font-weight:700;">60</div>
                </div>

                <div style="background:#F0FDF4;padding:22px;border-radius:12px;">
                    <div style="color:#475569;">Present</div>
                    <div style="font-size:32px;color:#15803D;font-weight:700;">54</div>
                </div>

                <div style="background:#FEF2F2;padding:22px;border-radius:12px;">
                    <div style="color:#475569;">Absent</div>
                    <div style="font-size:32px;color:#B91C1C;font-weight:700;">6</div>
                </div>

                <div style="background:#F5F3FF;padding:22px;border-radius:12px;">
                    <div style="color:#475569;">Attendance Rate</div>
                    <div style="font-size:32px;color:#6D28D9;font-weight:700;">90%</div>
                </div>

            </div>

            <div style="
                height:10px;
                background:#E2E8F0;
                border-radius:10px;
                margin-top:25px;
                overflow:hidden;
            ">
                <div style="
                    width:90%;
                    height:100%;
                    background:#4F46E5;
                    border-radius:10px;
                "></div>
            </div>

        </div>
    """)

    # ==========================================
    # STUDENT AND TEACHER PORTALS
    # ==========================================

    st.html("""
        <div id="portals" class="section-heading">
            One platform. Two experiences.
        </div>

        <div class="section-description">
            Designed for every student and educator.
        </div>
    """)

    st.html("""
        <style>
        .st-key-student_portal_card, .st-key-teacher_portal_card {
            background: #F5F7FF !important;
            border: 1px solid #DDE3F8 !important;
            border-radius: 18px !important;
            padding: 24px !important;
            transition: box-shadow 0.2s ease;
        }
        .st-key-student_portal_card:hover, .st-key-teacher_portal_card:hover {
            box-shadow: 0 8px 24px #4F46E515;
        }
        .portal-image {
            height: 160px;
            display: flex;
            align-items: center;
            justify-content: center;
        }
        .portal-image img {
            width: 160px;
            height: 150px;
            object-fit: contain;
        }
        .portal-title, .portal-description {
            text-align: center;
        }
        .portal-description {
            min-height: 85px;
        }
        </style>
    """)

    col1, col2 = st.columns(2, gap="large")

    with col1:
        with st.container(border=True, key="student_portal_card"):
            st.html("""
                <div class="portal-image">
                    <img src="https://i.ibb.co/844D9Lrt/mascot-student.png" alt="Student mascot">
                </div>
                <div class="portal-title">I'm a Student</div>
                <div class="portal-description">
                    Join classrooms, access your subjects and track your
                    attendance effortlessly using FaceID.
                </div>
            """)
            if st.button("Student Portal", type="primary", width="stretch", key="home_student"):
                st.session_state["login_type"] = "student"
                st.rerun()

    with col2:
        with st.container(border=True, key="teacher_portal_card"):
            st.html("""
                <div class="portal-image">
                    <img src="https://i.ibb.co/CsmQQV6X/mascot-prof.png" alt="Teacher mascot">
                </div>
                <div class="portal-title">I'm a Teacher</div>
                <div class="portal-description">
                    Create subjects, automate attendance and manage
                    classroom records from a single dashboard.
                </div>
            """)
            if st.button("Teacher Portal", type="primary", width="stretch", key="home_teacher"):
                st.session_state["login_type"] = "teacher"
                st.rerun()

    # ==========================================
    # INTERACTIVE FEATURE SHOWCASE
    # ==========================================

    st.html("""
        <div id="features" class="section-heading">
            Attendance management that makes a difference
        </div>

        <div class="section-description">
            Discover a smarter way to manage your classroom.
        </div>
    """)

    left, right = st.columns([1, 1.2], gap="large")

    feature_details = {
        "Intelligent face recognition": (
            "Identify registered students from classroom "
            "photographs and automatically prepare "
            "attendance results."
        ),

        "Voice-powered attendance": (
            "Recognize students from classroom audio "
            "using their registered voice profiles."
        ),

        "Instant QR enrollment": (
            "Students can join a subject using a QR code, "
            "shared link or subject code."
        ),

        "Classroom management": (
            "Create subjects, manage enrollments and "
            "organize classroom attendance."
        ),

        "Attendance reports": (
            "Review previous attendance sessions "
            "and track student participation."
        )
    }

    with left:

        selected_feature = st.radio(
            "Explore SnapClass features",
            list(feature_details.keys()),
            label_visibility="collapsed",
            key="homepage_feature"
        )

        st.html(f"""
            <div style="
                color:#475569;
                font-size:17px;
                line-height:1.8;
                margin-top:20px;
            ">
                {feature_details[selected_feature]}
            </div>
        """)

    with right:

        if selected_feature == "Intelligent face recognition":

            st.image(
                "https://i.ibb.co/844D9Lrt/mascot-student.png",
                width=190
            )

            st.success("Registered face identified")

            st.progress(100)

            st.caption("Illustrative face recognition preview")

        elif selected_feature == "Voice-powered attendance":

            st.markdown("#### Voice recognition preview")

            st.bar_chart({
                "Audio signal": [
                    2, 5, 3, 8, 4, 9, 3,
                    6, 10, 5, 2, 8, 4, 2
                ]
            })

            st.success("Example: Voice profile matched")

        elif selected_feature == "Instant QR enrollment":

            st.markdown("#### Join your classroom")

            st.code("TCS511", language=None)

            st.info(
                "Open the shared class link and confirm "
                "your enrollment after FaceID login."
            )

        elif selected_feature == "Classroom management":

            st.markdown("#### Sample subjects")

            st.dataframe({
                "Subject": [
                    "Computer Networks",
                    "Data Structures",
                    "Operating Systems"
                ],
                "Students": [60, 55, 58]
            }, hide_index=True, width="stretch")

        elif selected_feature == "Attendance reports":

            st.markdown("#### Sample attendance records")

            st.dataframe({
                "Subject": [
                    "Computer Networks",
                    "Data Structures",
                    "Operating Systems"
                ],
                "Present": [54, 50, 52],
                "Total": [60, 55, 58]
            }, hide_index=True, width="stretch")

    # ==========================================
    # FEATURE FLASHCARDS
    # ==========================================

    st.html("""
        <div class="section-heading">
            More than just an attendance system
        </div>

        <div class="section-description">
            Everything you need for a smarter classroom.
        </div>
    """)

    features = [
        (
            "01",
            "AI Face Recognition",
            "Identify registered students from classroom "
            "photos and simplify attendance marking.",
            "#EDF5FF"
        ),
        (
            "02",
            "Voice Attendance",
            "Mark attendance using registered voice "
            "profiles and classroom recordings.",
            "#FCEEF3"
        ),
        (
            "03",
            "QR Enrollment",
            "Join subjects instantly using shared "
            "class links and QR codes.",
            "#EAF7F0"
        ),
        (
            "04",
            "Subject Management",
            "Create and organize subjects and "
            "manage student enrollments.",
            "#FFF6E3"
        ),
        (
            "05",
            "Attendance Reports",
            "Access previous attendance sessions "
            "and monitor classroom participation.",
            "#F0ECFC"
        ),
        (
            "06",
            "Teacher Authentication",
            "Access the teacher dashboard using "
            "email and password authentication.",
            "#EAF5F8"
        )
    ]

    for start in range(0, len(features), 3):

        cols = st.columns(3, gap="medium")

        for col, feature in zip(cols, features[start:start + 3]):

            number, title, description, color = feature

            with col:

                st.html(f"""
                    <div class="feature-card"
                         style="background:{color};">

                        <div style="
                            color:#4F46E5;
                            font-size:32px;
                            font-weight:700;
                        ">
                            {number}
                        </div>

                        <div class="feature-title">
                            {title}
                        </div>

                        <div class="feature-description">
                            {description}
                        </div>

                    </div>
                """)

    # ==========================================
    # HOW IT WORKS
    # ==========================================

    st.html("""
        <div id="how-it-works" class="section-heading">
            Getting started is simple
        </div>

        <div class="section-description">
            Three simple steps to a smarter classroom.
        </div>
    """)

    steps = [
        (
            "01",
            "Create a classroom",
            "Teachers register, create subjects "
            "and share class enrollment codes."
        ),
        (
            "02",
            "Join your class",
            "Students register using FaceID "
            "and enroll in their subjects."
        ),
        (
            "03",
            "Mark attendance",
            "Teachers use face or voice recognition "
            "to prepare and save attendance records."
        )
    ]

    cols = st.columns(3, gap="medium")

    for col, step in zip(cols, steps):

        number, title, description = step

        with col:

            st.html(f"""
                <div class="step-card">

                    <div class="step-number">
                        {number}
                    </div>

                    <div class="feature-title">
                        {title}
                    </div>

                    <div class="feature-description">
                        {description}
                    </div>

                </div>
            """)

    # ==========================================
    # ABOUT SNAPCLASS
    # ==========================================

    st.html("""
        <div id="about" class="about-section">

            <div style="
                color:#4F46E5;
                font-size:13px;
                font-weight:600;
                letter-spacing:1px;
            ">
                ABOUT SNAPCLASS
            </div>

            <div style="
                color:#0F172A;
                font-size:34px;
                font-weight:700;
                margin-top:15px;
                line-height:1.3;
            ">
                Built for the classrooms of tomorrow.
            </div>

            <div style="
                color:#475569;
                font-size:17px;
                line-height:1.9;
                margin-top:20px;
            ">
                Traditional attendance consumes valuable
                classroom time and requires repetitive
                manual work.
                <br><br>
                SnapClass brings artificial intelligence
                into everyday education through face
                recognition, voice recognition and
                digital classroom management.
                <br><br>
                Our goal is to simplify attendance
                so teachers can focus more on teaching
                and students can focus more on learning.
            </div>

        </div>
    """)

    # ==========================================
    # FREQUENTLY ASKED QUESTIONS
    # ==========================================

    st.html("""
        <div id="faq" class="section-heading">
            Frequently asked questions
        </div>

        <div class="section-description">
            Everything you need to know about SnapClass.
        </div>
    """)

    faqs = [
        (
            "What is SnapClass?",
            "SnapClass is an AI-powered attendance "
            "and classroom management platform."
        ),
        (
            "How does face attendance work?",
            "Teachers upload classroom photographs. "
            "SnapClass identifies registered students "
            "and prepares attendance results."
        ),
        (
            "Is voice registration compulsory?",
            "No. Voice registration is optional "
            "for students."
        ),
        (
            "How can I enroll in a subject?",
            "Use the subject code, QR code or shared "
            "enrollment link provided by your teacher."
        ),
        (
            "Can teachers view previous attendance?",
            "Yes. Teachers can access saved attendance "
            "sessions through the Attendance Records tab."
        ),
        (
            "How do students log in?",
            "Students use FaceID to access their "
            "registered student profile."
        )
    ]

    for question, answer in faqs:

        with st.expander(question):
            st.write(answer)

    # ==========================================
    # FINAL CALL TO ACTION
    # ==========================================

    st.html("""
        <div class="cta-section">

            <div style="
                font-size:36px;
                font-weight:700;
                color:#FFFFFF;
                line-height:1.3;
            ">
                Your classroom deserves<br>
                smarter attendance.
            </div>

            <div style="
                color:#E0E7FF;
                font-size:17px;
                margin-top:15px;
            ">
                Start your journey with SnapClass today.
            </div>

            <a href="#portals" class="cta-button">
                Get Started with SnapClass
            </a>

        </div>
    """)

    # ==========================================
    # FOOTER
    # ==========================================

    footer_home()
