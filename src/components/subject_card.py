
import streamlit as st
from html import escape


def subject_card(name, code, section, stats=None, footer_callback=None):

    name = escape(str(name))
    code = escape(str(code))
    section = escape(str(section))

    # Main subject card
    html = f"""
<div style="
    background:#FFFFFF;
    border:1px solid #E2E8F0;
    border-top:5px solid #4F46E5;
    border-radius:18px;
    padding:25px;
    margin-bottom:15px;
    box-shadow:0 4px 15px rgba(15,23,42,0.05);
">

<div style="
    display:flex;
    align-items:center;
    justify-content:space-between;
    flex-wrap:wrap;
    gap:15px;
">

<div style="display:flex;align-items:center;gap:14px;">

<div style="
    background:#EEF2FF;
    color:#4F46E5;
    width:48px;
    height:48px;
    border-radius:12px;
    display:flex;
    align-items:center;
    justify-content:center;
    font-size:24px;
">
    📖
</div>

<div>
<div style="
    font-size:23px;
    font-weight:650;
    color:#0F172A;
    line-height:1.3;
">
    {name}
</div>

<div style="
    color:#64748B;
    font-size:14px;
    margin-top:5px;
">
    Section: {section}
</div>
</div>

</div>

<div style="
    background:#EEF2FF;
    color:#4338CA;
    font-size:13px;
    font-weight:600;
    padding:8px 14px;
    border-radius:8px;
">
    {code}
</div>

</div>

<div style="
    height:1px;
    background:#E2E8F0;
    margin:22px 0;
"></div>
"""

    # Attendance statistics
    if stats:

        html += """
<div style="
    display:grid;
    grid-template-columns:repeat(auto-fit,minmax(110px,1fr));
    gap:12px;
">
"""

        for icon, label, value in stats:

            icon = escape(str(icon))
            label = escape(str(label))
            value = escape(str(value))

            html += f"""
<div style="
    background:#F8FAFC;
    border:1px solid #E2E8F0;
    padding:16px;
    border-radius:12px;
">

<div style="
    color:#64748B;
    font-size:13px;
    font-weight:500;
">
    {icon} {label}
</div>

<div style="
    color:#0F172A;
    font-size:27px;
    font-weight:700;
    margin-top:7px;
">
    {value}
</div>

</div>
"""

        html += "</div>"

    # Close the main card
    html += "</div>"

    # Render HTML without Markdown indentation issues
    html = "\n".join(line.strip() for line in html.splitlines())

    st.markdown(html, unsafe_allow_html=True)

    # Keep existing button functionality
    if footer_callback:
        footer_callback()
