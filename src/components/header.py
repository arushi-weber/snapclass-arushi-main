import streamlit as st
import base64

def header_home():

    with open("assets/logo.png", "rb") as image:
        logo_base64 = base64.b64encode(image.read()).decode()

    st.markdown(f"""
        <div style="display:flex; flex-direction:column; align-items:center; justify-content:center; margin-bottom:30px; margin-top:10px">
            <img src="data:image/png;base64,{logo_base64}" style="height:100px;" />
            <h1 style="text-align:center; color:#E0E3FF">SNAP<br>CLASS</h1>
        </div>
    """, unsafe_allow_html=True)