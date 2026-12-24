
import streamlit as st
import base64
from pathlib import Path


def get_base64(path):
    with open(path, "rb") as f:
        return base64.b64encode(f.read()).decode()


def header_home():

    logo = get_base64("assets/logo.png")

    st.html(f"""
        <div style="
            display:flex;
            align-items:center;
            justify-content:space-between;
            flex-wrap:wrap;
            gap:20px;
            padding:12px 0 22px;
            border-bottom:1px solid #E2E8F0;
        ">
            <img src="data:image/png;base64,{logo}"
                 style="width:220px; max-width:100%; height:auto;"
                 alt="SnapClass Logo"/>

            <div style="
                display:flex;
                flex-wrap:wrap;
                gap:28px;
                font-size:15px;
                font-weight:500;
            ">
                <a href="#home" style="color:#334155;text-decoration:none;">Home</a>
                <a href="#features" style="color:#334155;text-decoration:none;">Features</a>
                <a href="#how-it-works" style="color:#334155;text-decoration:none;">How it works</a>
                <a href="#about" style="color:#334155;text-decoration:none;">About</a>
            </div>
        </div>
    """)


def header_dashboard():

    logo = get_base64("assets/logo.png")

    st.html(f"""
        <div style="
            display:flex;
            align-items:center;
            padding:10px 0;
        ">
            <img src="data:image/png;base64,{logo}"
                 style="width:220px; max-width:100%; height:auto;"
                 alt="SnapClass Logo"/>
        </div>
    """)
