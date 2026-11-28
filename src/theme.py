
import base64
from pathlib import Path

import streamlit as st


BASE_DIR = Path(__file__).resolve().parent.parent

BACKGROUND_IMAGE = (
    BASE_DIR / "assets" / "hobbiton_background.png"
)


def apply_theme():

    if not BACKGROUND_IMAGE.exists():
        st.warning("Background image not found.")
        return

    encoded_image = base64.b64encode(
        BACKGROUND_IMAGE.read_bytes()
    ).decode("utf-8")

    st.markdown(
        f"""
        <style>

        /* MAIN BACKGROUND */

        .stApp {{
            background-image:
                linear-gradient(
                    rgba(10, 22, 15, 0.65),
                    rgba(10, 22, 15, 0.80)
                ),
                url("data:image/png;base64,{encoded_image}");

            background-size: cover;
            background-position: center;
            background-repeat: no-repeat;
            background-attachment: fixed;
            color: #F4F1E8;
        }}

        /* MAIN CONTAINER */

        [data-testid="stMain"] {{
            background: transparent;
        }}

        /* HEADER */

        [data-testid="stHeader"] {{
            background: rgba(10, 22, 15, 0.65);
        }}

        /* SIDEBAR */

        [data-testid="stSidebar"] {{
            background: rgba(16, 35, 24, 0.94);
            border-right: 1px solid #D4AF37;
        }}

        /* TITLES */

        h1, h2, h3, h4 {{
            color: #D4AF37 !important;
            text-shadow: 1px 2px 4px #000000;
        }}

        /* TEXT */

        [data-testid="stMarkdownContainer"] p {{
            color: #F4F1E8;
        }}

        /* METRIC CARDS */

        [data-testid="stMetric"] {{
            background: rgba(16, 35, 24, 0.85);
            border: 1px solid #8C925E;
            border-radius: 12px;
            padding: 18px;
            box-shadow: 0 4px 12px rgba(0, 0, 0, 0.35);
        }}

        [data-testid="stMetricValue"] {{
            color: #D4AF37 !important;
        }}

        [data-testid="stMetricLabel"] {{
            color: #F4F1E8 !important;
        }}

        /* DATA TABLES */

        [data-testid="stDataFrame"] {{
            background: rgba(12, 25, 18, 0.95);
            border: 1px solid #52694F;
            border-radius: 8px;
            overflow: hidden;
        }}

        /* BUTTONS */

        .stButton > button,
        .stDownloadButton > button {{
            background-color: #203D2B;
            color: #F4F1E8;
            border: 1px solid #D4AF37;
            border-radius: 8px;
        }}

        .stButton > button:hover,
        .stDownloadButton > button:hover {{
            background-color: #D4AF37;
            color: #101B18;
        }}

        /* SEPARATORS */

        hr {{
            border-color: rgba(212, 175, 55, 0.45);
        }}

        /* SUBTITLE */

        .project-subtitle {{
            color: #F4F1E8;
            font-size: 17px;
            text-shadow: 1px 1px 3px #000000;
        }}

        /* FOOTER */

        .project-footer {{
            background: rgba(10, 22, 15, 0.85);
            color: #D4DCCF;
            font-size: 13px;
            text-align: center;
            padding: 20px;
            border-radius: 10px;
        }}

        </style>
        """,
        unsafe_allow_html=True
    )
