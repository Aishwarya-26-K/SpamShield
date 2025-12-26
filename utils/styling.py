import streamlit as st
from PIL import Image, UnidentifiedImageError

def apply_custom_background():
    st.markdown("""
    <style>
    html, body, .stApp {
        height: 100%;
        margin: 0;
        padding: 0;
        background: linear-gradient(-45deg, #0f2027, #203a43, #2c5364, #0f2027);
        background-size: 400% 400%;
        animation: gradientAnimation 15s ease infinite;
        font-family: 'Segoe UI', sans-serif;
    }

    @keyframes gradientAnimation {
        0% { background-position: 0% 50%; }
        50% { background-position: 100% 50%; }
        100% { background-position: 0% 50%; }
    }

    /* Transparent main container */
    .stApp {
        background-color: rgba(0, 0, 0, 0) !important;
    }

    /* Style text and headings */
    h1, h2, h3, h4, h5, h6, p, span, div {
        color: #ffffff !important;
    }

    /* Style sidebar */
    section[data-testid="stSidebar"] {
        background-color: #1e2a38 !important;
    }

    /* Style buttons */
    .stButton>button {
        background-color: #1f77b4;
        color: white;
        border: none;
        border-radius: 8px;
        padding: 0.5em 1em;
        font-weight: bold;
    }

    .stButton>button:hover {
        background-color: #145a8d;
        transition: background-color 0.3s ease;
    }

    /* Style input boxes */
    .stTextInput>div>div>input,
    .stTextArea>div>textarea,
    .stSelectbox>div>div>div>div {
        background-color: #2c3e50;
        color: white;
        border: 1px solid #1f77b4;
        border-radius: 6px;
    }

    </style>
    """, unsafe_allow_html=True)


def display_logo():
    try:
        image = Image.open("static/logo.png")
        st.image(image, width=150)
    except FileNotFoundError:
        st.warning("⚠️ Logo not found: Please add `static/logo.png`.")
    except UnidentifiedImageError:
        st.warning("⚠️ The logo file is not a valid image. Please check the format.")
    except Exception as e:
        st.warning(f"⚠️ Failed to load logo: {str(e)}")


