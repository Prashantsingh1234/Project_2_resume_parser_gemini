import os
import json
import tempfile
import streamlit as st
from dotenv import load_dotenv

from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_community.document_loaders import PyPDFLoader, Docx2txtLoader, TextLoader
from langchain_core.prompts import PromptTemplate


# ---------------------------
# LOAD ENV VARIABLES
# ---------------------------
load_dotenv(dotenv_path=".env")

API_KEY = os.getenv("GOOGLE_API_KEY") or os.getenv("GEMINI_API_KEY")

# Debug (remove later)
print("API KEY FOUND:", "YES" if API_KEY else "NO")
print("WORKING DIR:", os.getcwd())


# ---------------------------
# STREAMLIT FAIL SAFE
# ---------------------------
if not API_KEY:
    st.error("""
    ❌ API KEY NOT FOUND
    
    Fix Steps:
    1️⃣ Create .env file in same folder as app.py
    2️⃣ Add: GOOGLE_API_KEY=your_key
    3️⃣ Restart Streamlit
    """)
    st.stop()


# ---------------------------
# INIT LLM (LATEST PARAM)
# ---------------------------
try:
    llm = ChatGoogleGenerativeAI(
        model="gemini-2.0-flash",
        api_key=API_KEY,
        temperature=0.2
    )
except Exception as e:
    st.error(f"LLM Init Failed: {str(e)}")
    st.stop()


# ---------------------------
# PROMPT TEMPLATE
# ---------------------------
PROMPT_TEMPLATE = """
You are an expert resume parser.

Extract data and return ONLY valid JSON:

{{
  "Name": "...",
  "Email": "...",
  "Phone": "...",
  "LinkedIn": "...",
  "Skills": [...],
  "Education": [...],
  "Experience": [...],
  "Projects": [...],
  "Certifications": [...],
  "Languages": [...]
}}

Rules:
- If missing → "No idea"
- Only JSON output

Resume:
{text}
"""

prompt = PromptTemplate(
    template=PROMPT_TEMPLATE,
    input_variables=["text"]
)


# ---------------------------
# FILE LOADER
# ---------------------------
def load_resume_docs(uploaded_file):
    try:
        suffix = uploaded_file.name.split(".")[-1]

        with tempfile.NamedTemporaryFile(delete=False, suffix=f".{suffix}") as tmp:
            tmp.write(uploaded_file.getbuffer())
            temp_path = tmp.name

        if suffix == "pdf":
            loader = PyPDFLoader(temp_path)
        elif suffix == "docx":
            loader = Docx2txtLoader(temp_path)
        elif suffix == "txt":
            loader = TextLoader(temp_path)
        else:
            return None

        docs = loader.load()

        os.remove(temp_path)

        return docs

    except Exception as e:
        st.error(f"File Error: {str(e)}")
        return None


# ---------------------------
# STREAMLIT UI
# ---------------------------
def main():

    st.set_page_config(
        page_title="Resume Parser",
        page_icon="📄",
        layout="centered"
    )

    st.title("📄 AI Resume Parser (Gemini + LangChain)")

    uploaded_file = st.file_uploader(
        "Upload Resume",
        type=["pdf", "docx", "txt"]
    )

    if uploaded_file:

        docs = load_resume_docs(uploaded_file)

        if not docs:
            st.error("Unsupported file")
            return

        full_text = "\n\n".join([d.page_content for d in docs])

        st.subheader("Resume Preview")
        st.text_area("Text", full_text[:4000], height=200)

        if st.button("Extract Data"):

            try:
                formatted_prompt = prompt.format(text=full_text)

                response = llm.invoke(formatted_prompt)

                parsed = json.loads(response.content)

                st.success("Extraction Complete")
                st.json(parsed)

            except json.JSONDecodeError:
                st.warning("Model returned non-JSON")
                st.write(response.content)

            except Exception as e:
                st.error(f"LLM Error: {str(e)}")


# ---------------------------
# RUN
# ---------------------------
if __name__ == "__main__":
    main()
