import streamlit as st
import requests
from PIL import Image

icon = Image.open("images/logo.png")

st.set_page_config(
    page_title="Symptom checker",
    page_icon=icon,
    layout="wide"
)

if "user_id" not in st.session_state or st.session_state["user_id"] is None:
    st.warning("Please login first")
    st.stop()

st.title("🩺 Symptom Checker")

symptoms = st.text_input("Enter Symptoms")
age = st.number_input("Enter Age", min_value=1, max_value=120)
gender = st.selectbox("Select Gender", ["Male", "Female", "Other"])
medicines = st.text_input("Enter Medicines Taken")
experience = st.text_area("Describe Experience after taking medicine")

if st.button("Analyze Symptoms"):

    data = {
        "symptoms": symptoms,
        "age": age,
        "gender": gender,
        "medicines": medicines,
        "experience": experience,
        "user_id": st.session_state["user_id"]
    }


    with st.spinner("🧠 AI analyzing symptoms and checking risk..."):

        response = requests.post(
            "http://127.0.0.1:5000/analyze_symptoms",
            json=data
        )

    if response.status_code == 200:
        result = response.json()

        st.subheader("Result")
        st.subheader("🩺 Advice")

        for adv in result["advice"]:
            st.info(adv)

        st.subheader("⚠️ Risk Assessment")

        risk = result.get("risk_percent", 0)
        level = result.get("risk_level", "LOW")

        st.progress(risk / 100)

        st.write("Risk Percent:", risk, "%")

        if level == "HIGH":
            st.error("🚨 HIGH RISK - Consult a doctor immediately")
        elif level == "MEDIUM":
            st.warning("⚠️ MEDIUM RISK - Monitor symptoms carefully")
        else:
            st.success("✅ LOW RISK")

        st.subheader("🧠 AI Explanation")
        st.write(result["ai_explanation"])

        report = f"""
            MEDSAFE AI REPORT
        -----------------------

            Symptoms: {symptoms}

            Medicines: {medicines}

            Risk Percent: {risk}%

            Risk Level: {level}
                """

        st.download_button(
            label="📄 Download Medical Report",
            data=report,
            file_name="medsafe_report.txt",
            mime="text/plain"
        )

    else:
        st.error(response.text)