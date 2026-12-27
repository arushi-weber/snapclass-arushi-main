
import streamlit as st


def style_background_home():

    st.markdown("""
        <style>
            .stApp {
                background: #FFFFFF !important;
            }

            .block-container {
                max-width: 1280px !important;
                padding-top: 2rem !important;
                padding-bottom: 2rem !important;
            }
        </style>
    """, unsafe_allow_html=True)


def style_background_dashboard():

    st.markdown("""
        <style>
            .stApp {
                background: #F8FAFC !important;
            }

            .block-container {
                max-width: 1200px !important;
                padding-top: 2rem !important;
                padding-bottom: 2rem !important;
            }
        </style>
    """, unsafe_allow_html=True)


def style_base_layout():

    st.markdown("""
        <style>

        @import url('https://fonts.googleapis.com/css2?family=Outfit:wght@300;400;500;600;700;800&display=swap');

        /* ==============================
           GLOBAL FONT AND TEXT
        ============================== */

        .stApp {
            font-family: 'Outfit', sans-serif;
            color: #0F172A;
        }

        h1, h2, h3, h4, h5, h6 {
            font-family: 'Outfit', sans-serif !important;
            color: #0F172A !important;
            letter-spacing: -0.5px;
        }

        h1 {
            font-size: 3rem !important;
            font-weight: 700 !important;
            line-height: 1.15 !important;
        }

        h2 {
            font-size: 2rem !important;
            font-weight: 600 !important;
            line-height: 1.3 !important;
        }

        h3 {
            font-size: 1.4rem !important;
            font-weight: 600 !important;
        }

        p, label {
            font-family: 'Outfit', sans-serif !important;
        }

        /* ==============================
           STREAMLIT DEFAULT ELEMENTS
        ============================== */

        #MainMenu {
            visibility: hidden;
        }

        footer {
            visibility: hidden;
        }

        [data-testid="stHeader"] {
            background: transparent !important;
        }

        hr {
            border-color: #E2E8F0 !important;
        }

        /* ==============================
           BUTTONS
        ============================== */

        .stButton button,
        .stDownloadButton button,
        .stFormSubmitButton button {
            font-family: 'Outfit', sans-serif !important;
            border-radius: 10px !important;
            min-height: 44px !important;
            padding: 10px 22px !important;
            font-weight: 500 !important;
            transition: all 0.2s ease !important;
        }

        button[kind="primary"] {
            background: #4F46E5 !important;
            color: #FFFFFF !important;
            border: 1px solid #4F46E5 !important;
        }

        button[kind="primary"]:hover {
            background: #4338CA !important;
            border-color: #4338CA !important;
            box-shadow: 0 4px 12px #4F46E530;
        }

        button[kind="secondary"] {
            background: #FFFFFF !important;
            color: #4F46E5 !important;
            border: 1px solid #C7D2FE !important;
        }

        button[kind="secondary"]:hover {
            background: #EEF2FF !important;
            border-color: #4F46E5 !important;
        }

        button[kind="tertiary"] {
            background: transparent !important;
            color: #475569 !important;
            border: none !important;
        }

        button[kind="tertiary"]:hover {
            background: #EEF2FF !important;
            color: #4F46E5 !important;
        }

        button:disabled {
            opacity: 0.5 !important;
            cursor: not-allowed !important;
        }

        /* ==============================
           INPUT FIELDS
        ============================== */

        .stTextInput div[data-baseweb="input"],
        .stNumberInput div[data-baseweb="input"],
        .stTextArea div[data-baseweb="textarea"] {
            background: #FFFFFF !important;
            border: 1px solid #CBD5E1 !important;
            border-radius: 10px !important;
        }

        .stTextInput input,
        .stNumberInput input,
        .stTextArea textarea {
            color: #0F172A !important;
            background: #FFFFFF !important;
        }

        .stTextInput div[data-baseweb="input"]:focus-within {
            border-color: #4F46E5 !important;
            box-shadow: 0 0 0 3px #4F46E515;
        }

        .stTextInput input::placeholder {
            color: #94A3B8 !important;
        }

        .stTextInput button {
            background: transparent !important;
            color: #64748B !important;
            border: none !important;
        }

        .stTextInput div[data-baseweb="input"] > div:last-child {
            background: transparent !important;
        }

        [data-testid="stWidgetLabel"] p {
            color: #334155 !important;
            font-weight: 500 !important;
        }

        /* ==============================
           DROPDOWNS
        ============================== */

        div[data-baseweb="select"] > div {
            background: #FFFFFF !important;
            border: 1px solid #CBD5E1 !important;
            border-radius: 10px !important;
            color: #0F172A !important;
        }

        /* ==============================
        POPUP DIALOGS
        ============================== */

        div[role="dialog"],
        [data-testid="stDialog"] div[data-baseweb="modal"],
        [data-testid="stDialog"] div[role="dialog"] {
            background-color: #FFFFFF !important;
            color: #0F172A !important;
            border-radius: 18px !important;
        }

        /* Dialog container */

        div[role="dialog"] {
            border: 1px solid #E2E8F0 !important;
            box-shadow: 0 20px 60px #0F172A25 !important;
        }

        /* Dialog inner containers */

        div[role="dialog"] > div,
        div[role="dialog"] [data-testid="stVerticalBlock"] {
            background-color: #FFFFFF !important;
        }

        /* Dialog headings and text */

        div[role="dialog"] h1,
        div[role="dialog"] h2,
        div[role="dialog"] h3,
        div[role="dialog"] p,
        div[role="dialog"] label {
            color: #0F172A !important;
        }

        /* Close button */

        div[role="dialog"] button[aria-label="Close"] {
            background: transparent !important;
            color: #64748B !important;
        }

        /* Information message */

        div[role="dialog"] [data-testid="stAlert"]
        div[data-baseweb="notification"] {
            background-color: #EFF6FF !important;
            border-radius: 10px !important;
            color: #1D4ED8 !important;
        }

        /* Dialog button text */

        div[role="dialog"] button[kind="primary"] p {
            color: #FFFFFF !important;
        }

        div[role="dialog"] button[kind="secondary"] p {
            color: #4F46E5 !important;
        }

        /* ==============================
           CAMERA AND FILE UPLOAD
        ============================== */

        [data-testid="stFileUploaderDropzone"] {
            background: #F1F5F9 !important;
            border: 1px dashed #A5B4FC !important;
            border-radius: 12px !important;
        }

        .stCameraInput label {
            color: #334155 !important;
        }

        /* ==============================
           EXPANDERS
        ============================== */

        [data-testid="stExpander"] details {
            background: #FFFFFF !important;
            border: 1px solid #E2E8F0 !important;
            border-radius: 12px !important;
        }

        /* ==============================
           DATA TABLES
        ============================== */

        [data-testid="stDataFrame"] {
            border-radius: 12px !important;
            overflow: hidden;
        }

        /* ==============================
           RESPONSIVE DESIGN
        ============================== */

        @media (max-width: 768px) {

            .block-container {
                padding-left: 1rem !important;
                padding-right: 1rem !important;
            }

            h1 {
                font-size: 2.2rem !important;
            }

            h2 {
                font-size: 1.6rem !important;
            }
        }

        </style>
    """, unsafe_allow_html=True)
