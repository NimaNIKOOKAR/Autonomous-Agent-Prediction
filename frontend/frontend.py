import streamlit as st
import requests

st.set_page_config(
    page_title="AI Data Analyst",
    page_icon="📊"
)

st.title("AI Data Analysis Agent")

st.caption(
    "Ask questions about the available dataset."
)

question = st.text_area(
    "Your question",
    placeholder="Analyze sales and report the mean."
)

if st.button("Analyze"):

    if not question.strip():

        st.warning("Enter a question.")

    else:

        try:

            with st.spinner("Running the agent..."):

                response = requests.post(
                    "http://localhost:8000/ask",
                    json={
                        "question": question
                    },
                    timeout=70
                )

                response.raise_for_status()

            st.markdown(
                response.json()["answer"]
            )

        except requests.RequestException:

            st.error(
                "The agent service is unavailable "
                "or the request failed."
            )