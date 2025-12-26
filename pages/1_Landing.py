# --- 1_Landing.py ---
import streamlit as st
from utils.styling import apply_custom_background, display_logo


st.set_page_config(page_title="SpamShield - Welcome", page_icon="🛡️", layout="centered")
apply_custom_background()
display_logo()

st.title("Welcome to SpamShield")

st.markdown("""
    ### Your Trusted Companion for Email Spam Detection

    🔍 **Scan suspicious emails with precision**  
    📊 **Track predictions and feedback across sessions**  
    💬 **User-friendly interface with vibrant blue theme**

    ---

    Get started by navigating through the tabs on the left to:

    - Login to your account
    - Use our spam detector
    - Analyze files or Gmail inbox
    - Share your feedback to improve accuracy
""")

st.markdown("""
    <div class="blue-button">
        <a href="/2_Login" target="_self">
            <button>Login to Get Started</button>
        </a>
    </div>
""", unsafe_allow_html=True)

st.markdown("""
    <br><br>
    <hr style="border-top: 1px solid #0059b3;">
    <center>
        <small style="color:#003366;">&copy; 2025 SpamShield | Secure Your Inbox</small>
    </center>
""", unsafe_allow_html=True)
