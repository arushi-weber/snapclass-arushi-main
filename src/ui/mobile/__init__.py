from pathlib import Path
import streamlit as st


def apply_mobile_ui():
    """Load responsive styles in the main Streamlit document."""
    css = (Path(__file__).parent / 'responsive.css').read_text(encoding='utf-8')
    st.html(f'<style>{css}</style>')
