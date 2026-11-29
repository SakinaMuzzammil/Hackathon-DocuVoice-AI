import os
import streamlit as st
from pypdf import PdfReader
from google import genai

st.set_page_config(page_title="DocuVoice AI", page_icon="📄")
st.title("📄 DocuVoice AI — Smart PDF Assistant")

api_key = os.getenv("GEMINI_API_KEY") or st.sidebar.text_input("Enter Gemini API Key", type="password")
uploaded_file = st.file_uploader("Upload your PDF document", type="pdf")

if uploaded_file and api_key:
    client = genai.Client(api_key=api_key)
    reader = PdfReader(uploaded_file)
    text = "\n".join([page.extract_text() or "" for page in reader.pages])
    
    st.success(f"Loaded {len(reader.pages)} pages successfully!")
    question = st.text_input("Ask a question about this PDF:")

    if question:
        with st.spinner("Analyzing document..."):
            prompt = f"Answer based only on this document:\n\n{text[:20000]}\n\nQuestion: {question}"
            response = client.models.generate_content(
                model="gemini-2.5-flash",
                contents=prompt
            )
            st.markdown("### 💡 Answer")
            st.write(response.text)
elif uploaded_file and not api_key:
    st.warning("Please enter your Gemini API key in the sidebar to ask questions.")
