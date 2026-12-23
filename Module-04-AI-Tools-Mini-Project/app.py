
import os
import streamlit as st
from dotenv import load_dotenv
from google import genai

# Load environment variables
load_dotenv()

# Configure Gemini
api_key = os.getenv("GEMINI_API_KEY")

# Page configuration
st.set_page_config(
    page_title="AI Study Assistant",
    page_icon="🎓",
    layout="centered"
)

st.title("🎓 AI-Powered Study Assistant")
st.write("Your personal AI assistant for learning and studying!")

# Check API key
if not api_key:
    st.error("Gemini API key not found. Please check your .env file.")
    st.stop()

# Initialize Gemini client
client = genai.Client(api_key=api_key)

# Select study task
task = st.selectbox(
    "Choose what you want to do:",
    [
        "Ask a Question",
        "Summarize a Topic",
        "Generate Quiz Questions",
        "Explain in Simple Words"
    ]
)

# User input
user_input = st.text_area(
    "Enter your topic or question:",
    placeholder="Example: Explain Artificial Intelligence"
)

# Generate response
if st.button("Generate Response"):
    if not user_input.strip():
        st.warning("Please enter a question or topic.")
    else:
        if task == "Ask a Question":
            prompt = f"Answer this question clearly: {user_input}"

        elif task == "Summarize a Topic":
            prompt = f"Summarize this topic into simple study notes: {user_input}"

        elif task == "Generate Quiz Questions":
            prompt = (
                f"Create 5 multiple-choice quiz questions about {user_input}. "
                "Include four options and the correct answer."
            )

        else:
            prompt = (
                f"Explain this topic in very simple words with examples: "
                f"{user_input}"
            )

        with st.spinner("Gemini is generating your response..."):
            try:
                response = client.models.generate_content(
                    model="gemini-3.5-flash-lite",
                    contents=prompt
                )

                st.subheader("AI Generated Response")
                st.write(response.text)

            except Exception as error:
                st.error(f"Something went wrong: {error}")

# Footer
st.divider()
st.caption("Powered by Google Gemini API and Streamlit")
