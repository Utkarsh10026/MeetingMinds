import streamlit as st
import requests

st.set_page_config(page_title="MeetingMind", layout="centered")

st.title("🧠 MeetingMind – AI Meeting Notes & Action Items")

st.markdown("Upload a `.txt` transcript or `.mp3` audio from Zoom/Teams.")

uploaded_file = st.file_uploader("Upload Transcript or Audio", type=["txt", "mp3", "wav"])

if uploaded_file is not None:
    with st.spinner("Analyzing meeting..."):
        try:
            files = {"file": (uploaded_file.name, uploaded_file.read())}
            response = requests.post("http://127.0.0.1:8000/meeting/analyze/", files=files)

            if response.status_code == 200:
                result = response.json()
                st.success("✅ Analysis Complete!")

                st.subheader("📄 Summary")
                st.write(result.get("summary", "No summary found."))

                st.subheader("📝 Action Items")
                for item in result.get("action_items", []):
                    st.markdown(f"- {item}")

                st.subheader("📌 Key Decisions")
                for d in result.get("decisions", []):
                    st.markdown(f"- {d}")

                st.subheader("⏰ Deadlines")
                for dl in result.get("deadlines", []):
                    st.markdown(f"- {dl}")

                st.subheader("🙂 Overall Sentiment")
                st.write(result.get("sentiment", "Unknown"))

            else:
                st.error("❌ Failed to analyze the file.")
                st.text(f"Status: {response.status_code}")
                st.text(response.text)

        except Exception as e:
            st.error("❌ Exception during request.")
            st.exception(e)
