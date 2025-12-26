# --- 2_Login.py ---

import streamlit as st
import streamlit_authenticator as stauth
import json
from utils.styling import apply_custom_background, display_logo

# Set up page
st.set_page_config(page_title="Login | SpamShield", page_icon="🔐", layout="centered")
apply_custom_background()
display_logo()

# Load config file
try:
    with open('credentials.json') as file:
        config = json.load(file)

    # Validate config structure before proceeding
    required_keys = ['credentials', 'cookie']
    if all(key in config for key in required_keys):
        authenticator = stauth.Authenticate(
            credentials=config['credentials'],
            cookie_name=config['cookie']['name'],
            key=config['cookie']['key'],
            cookie_expiry_days=config['cookie']['expiry_days']
        )

        fields = {
            "Form name": "Login",
            "Username": "Enter your username",
            "Password": "Enter your password"
        }

        auth_result = authenticator.login(fields=fields, location='main')

        if auth_result:
            name, auth_status, username = auth_result

            if auth_status:
                st.success(f"Welcome {name} 👋")
                st.session_state["name"] = name
                st.session_state["username"] = username
                st.session_state["authenticated"] = True
            elif auth_status is False:
                st.error("Invalid username or password ❌")
            else:
                st.info("Please enter your login details.")
        else:
            st.info("Please submit the login form.")
    else:
        st.error("credentials.json is missing required keys.")
except FileNotFoundError:
    st.error("credentials.json not found.")
except json.JSONDecodeError:
    st.error("Error reading credentials.json. Please check its format.")
except Exception as e:
    st.error(f"Unexpected error: {e}")





