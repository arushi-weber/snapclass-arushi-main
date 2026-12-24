
import streamlit as st


def footer_home():

    st.html("""
<div style="
    background:#0F172A;
    color:#F8FAFC;
    padding:36px;
    border-radius:18px;
    margin-top:48px;
">

    <div style="
        display:grid;
        grid-template-columns:repeat(auto-fit,minmax(160px,1fr));
        gap:28px;
    ">

        <div>
            <div style="font-size:28px;font-weight:700;">
                Snap<span style="color:#A5B4FC;">Class</span>
            </div>

            <p style="color:#CBD5E1;line-height:1.7;">
                Smarter attendance.<br>
                Better classrooms.<br>
                Powered by intelligent recognition.
            </p>
        </div>

        <div>
            <div style="font-size:17px;font-weight:600;margin-bottom:15px;">
                Explore
            </div>

            <p><a href="#home" style="color:#CBD5E1;text-decoration:none;">Home</a></p>
            <p><a href="#features" style="color:#CBD5E1;text-decoration:none;">Features</a></p>
            <p><a href="#how-it-works" style="color:#CBD5E1;text-decoration:none;">How it works</a></p>
        </div>

        <div>
            <div style="font-size:17px;font-weight:600;margin-bottom:15px;">
                Platform
            </div>

            <p><a href="#portals" style="color:#CBD5E1;text-decoration:none;">Student Portal</a></p>
            <p><a href="#portals" style="color:#CBD5E1;text-decoration:none;">Teacher Portal</a></p>
        </div>

        <div>
            <div style="font-size:17px;font-weight:600;margin-bottom:15px;">
                About
            </div>

            <p><a href="#about" style="color:#CBD5E1;text-decoration:none;">Our Mission</a></p>
            <p><a href="#faq" style="color:#CBD5E1;text-decoration:none;">FAQs</a></p>
        </div>

    </div>

    <div style="
        border-top:1px solid #334155;
        margin-top:28px;
        padding-top:22px;
        text-align:center;
        color:#CBD5E1;
        font-size:14px;
    ">
        © 2026 SnapClass • Learn • Practice • Grow
    </div>

</div>
""")


def footer_dashboard():

    st.html("""
<div style="
    text-align:center;
    color:#64748B;
    font-size:14px;
    padding:25px 0;
    margin-top:40px;
    border-top:1px solid #E2E8F0;
">
    © 2026 SnapClass • Learn • Practice • Grow
</div>
""")
