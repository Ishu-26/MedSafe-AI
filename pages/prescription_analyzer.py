import streamlit as st
import requests
from PIL import Image

icon = Image.open("images/logo.png")

st.set_page_config(
    page_title="Prescription Analyzer",
    page_icon=icon,
    layout="wide"
)

# Login check
if "user_id" not in st.session_state or st.session_state["user_id"] is None:
    st.warning("Please login first")
    st.stop()

st.title("💊 Prescription Analyzer")

file = st.file_uploader("Upload Prescription Image", type=["jpg", "png", "jpeg"])

if st.button("🔬 Analyze Prescription"):

    if file is not None:

        with st.spinner("🔍 Reading prescription... AI analyzing medicines..."):

            files = {"image": file}
            data = {"user_id": st.session_state.get("user_id")}

            response = requests.post(
                "http://127.0.0.1:5000/analyze_prescription",
                files=files,
                data=data
            )

        st.success("Analysis Completed ✅")

        if response.status_code == 200:

            result = response.json()

            st.subheader("Analysis Result")

            st.subheader("💊 Medicines Detected")
            for med in result["medicines"]:
                st.success(med)

            st.subheader("⚠️ Interaction Warnings")

            if result["warnings"]:
                for w in result["warnings"]:
                    st.warning(w)
            else:
                st.success("No dangerous interactions detected")

            st.subheader("🧠 AI Summary")
            st.info(result.get("summary", "No summary available"))

        else:
            st.error(response.text)

    else:
        st.warning("Please upload a prescription image")