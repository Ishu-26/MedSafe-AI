import streamlit as st
import requests
from PIL import Image

icon = Image.open("images/logo.png")

st.set_page_config(
    page_title="History dashboard",
    page_icon=icon,
    layout="wide"
)
if "user_id" not in st.session_state:
    st.warning("Please login first")
    st.stop()

st.title("📊 Medical History Dashboard")

# Prescription History


st.subheader("💊 Prescription History")

response = requests.get(
    "http://127.0.0.1:5000/history/prescriptions",
    params={"user_id": st.session_state["user_id"]}
)

if response.status_code == 200:
    data = response.json()

    for item in data:
        with st.expander(f"Prescription ID: {item['id']}"):
            st.write("Medicines:", item["medicines"])

else:
    st.error("Could not load prescription history")


# Interaction History

st.subheader("⚠ Drug Interaction History")

response = requests.get(
    "http://127.0.0.1:5000/history/interactions",
    params={"user_id": st.session_state["user_id"]}
)

if response.status_code == 200:
    data = response.json()

    for item in data:
        with st.expander(f"Interaction ID: {item['id']}"):
            st.write("Medicines:", item["medicines"])
            st.write("Warnings:", item["warnings"])

else:
    st.error("Could not load interaction history")


# Side Effect History


st.subheader("🩺 Side Effect Analysis History")

response = requests.get(
    "http://127.0.0.1:5000/history/sideeffects",
    params={"user_id": st.session_state["user_id"]}
)

if response.status_code == 200:
    data = response.json()

    for item in data:
        with st.expander(f"Log ID: {item['id']}"):
            st.write("Age:", item["age"])
            st.write("Gender:", item["gender"])
            st.write("Medicines:", item["medicines"])
            st.write("Symptoms:", item["symptoms"])
            st.write("Experience:", item["experience"])
            st.write("Risk:", item["risk_percent"], "%")
            st.write("Risk Level:", item["risk_level"])

else:
    st.error("Could not load side effect history")