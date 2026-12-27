"""Compatibility bridge for earlier mobile UI imports."""
from src.ui.mobile import apply_mobile_ui


def style_mobile_layout():
    # app.py now installs the stylesheet once per full run.
    pass


def style_student_mobile():
    # Retain compatibility with earlier student screen edits.
    pass
