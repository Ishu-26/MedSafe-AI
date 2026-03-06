import streamlit as st
import requests
from PIL import Image

icon = Image.open("images/logo.png")

st.set_page_config(
    page_title="MedSafe AI",
    page_icon=icon,
    layout="wide"
)

#  CUSTOM CSS 

st.markdown("""
<style>

.main {
    background-color: #f7f9fc;
}

h1, h2, h3 {
    color: #2c3e50;
}

.stButton>button {
    background-color: #2e86de;
    color: white;
    border-radius: 8px;
    padding: 8px 16px;
}

.stButton>button:hover {
    background-color: #1b4f72;
}

.feature-card {
    padding:20px;
    border-radius:10px;
    background-color:white;
    box-shadow:0px 4px 12px rgba(0,0,0,0.1);
    text-align:center;
}

</style>
""", unsafe_allow_html=True)

# ---------------- SESSION INIT ----------------

if "user_id" not in st.session_state:
    st.session_state["user_id"] = None



st.sidebar.image("images/doctor.png", width=120)
st.sidebar.title("MedSafe AI")

# LOGIN / SIGNUP PAGE 

if st.session_state["user_id"] is None:

    st.title("MedSafe AI Authentication")
    st.write("AI powered system to detect medicine risks, interactions, and side effects.")

    col1, col2 = st.columns([1,1])

    with col1:

        tab1, tab2 = st.tabs(["Login", "Signup"])

        #  LOGIN 
        with tab1:

            st.subheader("Login to your account")

            email = st.text_input("Email", key="login_email")
            password = st.text_input("Password", type="password", key="login_password")

            if st.button("Login"):

                try:
                    response = requests.post(
                        "http://127.0.0.1:5000/login",
                        json={"email": email, "password": password}
                    )

                    if response.status_code == 200:

                        user = response.json()
                        st.session_state["user_id"] = user["user_id"]

                        st.success("Login successful!")
                        st.rerun()

                    else:
                        st.error("Invalid email or password")

                except requests.exceptions.RequestException:
                    st.error("Cannot connect to backend server")

        #  SIGNUP 

        with tab2:

            st.subheader("Create a new account")

            name = st.text_input("Name", key="signup_name")
            email = st.text_input("Email", key="signup_email")
            password = st.text_input("Password", type="password", key="signup_password")

            if st.button("Create Account"):

                if name == "" or email == "" or password == "":
                    st.warning("Please fill all fields")

                else:

                    data = {
                        "name": name,
                        "email": email,
                        "password": password
                    }

                    try:

                        response = requests.post(
                            "http://127.0.0.1:5000/signup",
                            json=data
                        )

                        if response.status_code == 200:
                            st.success("Account created successfully! Please login.")

                        else:
                            error_msg = response.json().get("error", "Signup failed")
                            st.error(error_msg)

                    except:
                        st.error("Cannot connect to backend server")

  

    with col2:
        st.image("images/logo.png", use_container_width=True)

# MAIN DASHBOARD 

else:

    

    st.title("💊 MedSafe AI Dashboard")

    st.write("""
Welcome to **MedSafe AI**

This platform helps analyze medical prescriptions and symptoms using AI.
""")

    st.markdown("---")

    st.subheader("System Features")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.markdown("""
<div class="feature-card">

### 📄 Prescription Analyzer

Upload prescription images  
Extract medicines using OCR  
Detect risky drug interactions

</div>
""", unsafe_allow_html=True)

    with col2:
        st.markdown("""
<div class="feature-card">

### ⚠ Drug Interaction Detection

Detect dangerous medicine combinations 
Identify potential prescription errors
Keep yourself safe from medications!

</div>
""", unsafe_allow_html=True)

    with col3:
        st.markdown("""
<div class="feature-card">

### 🧠 Symptom Risk Predictor

Analyze symptoms with AI  
Predict possible side effects  
Generate medical alerts

</div>
""", unsafe_allow_html=True)

    st.markdown("---")

    st.info("Use the sidebar menu to access: Symptom Checker, Prescription Analyzer, and History Dashboard.")

#  LOGOUT 

if st.session_state.get("user_id"):

   

    if st.sidebar.button("Logout"):

        st.session_state["user_id"] = None
        st.success("Logged out successfully")
        st.rerun()








