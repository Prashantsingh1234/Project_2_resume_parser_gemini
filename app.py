import os
import re
import json
import tempfile
import streamlit as st
from dotenv import load_dotenv

from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_community.llms import CTransformers
from langchain_community.document_loaders import PyPDFLoader, Docx2txtLoader, TextLoader
from langchain_core.prompts import PromptTemplate


# ---------------------------
# LOAD ENV VARIABLES
# ---------------------------
load_dotenv(dotenv_path=".env")

GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY") or os.getenv("GEMINI_API_KEY")
LLAMA_MODEL_PATH = os.getenv("LLAMA_MODEL_PATH", r"D:\gen ai project\langchain projects\project_1_blog_generator\models\llama-2-7b-chat.ggmlv3.q8_0.bin")


# ---------------------------
# PROMPT TEMPLATE
# ---------------------------
PROMPT_TEMPLATE = """You are an expert resume parser.

Extract data from the resume below and return ONLY a valid JSON object with no additional text.

Output format:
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
- Return ONLY the JSON object, no explanations
- If a field is not found, use "Not found"
- Skills, Education, Experience, Projects, Certifications, Languages should be arrays

Resume:
{text}

JSON Output:"""

prompt = PromptTemplate(
    template=PROMPT_TEMPLATE,
    input_variables=["text"]
)


# ---------------------------
# JSON EXTRACTION HELPER
# ---------------------------
def extract_json_from_response(text):
    """Extract JSON from model response that may contain extra text"""
    
    # Try to find JSON in code blocks first
    code_block_match = re.search(r'```(?:json)?\s*(\{.*?\})\s*```', text, re.DOTALL)
    if code_block_match:
        return code_block_match.group(1)
    
    # Try to find JSON object directly
    json_match = re.search(r'\{[^{}]*(?:\{[^{}]*\}[^{}]*)*\}', text, re.DOTALL)
    if json_match:
        return json_match.group(0)
    
    # Return original text if no JSON found
    return text


# ---------------------------
# LLM INITIALIZATION
# ---------------------------
@st.cache_resource
def get_gemini_llm():
    """Initialize Google Gemini LLM"""
    if not GOOGLE_API_KEY:
        return None
    
    try:
        llm = ChatGoogleGenerativeAI(
            model="gemini-2.0-flash",
            api_key=GOOGLE_API_KEY,
            temperature=0.1
        )
        return llm
    except Exception as e:
        st.error(f"Gemini Init Failed: {str(e)}")
        return None


@st.cache_resource
def get_llama_llm():
    """Initialize Local LLaMA LLM using CTransformers"""
    if not os.path.exists(LLAMA_MODEL_PATH):
        return None
    
    try:
        llm = CTransformers(
            model=LLAMA_MODEL_PATH,
            model_type="llama",
            config={
                "temperature": 0.1,
                "max_new_tokens": 2000,
                "context_length": 4096
            }
        )
        return llm
    except Exception as e:
        st.error(f"LLaMA Init Failed: {str(e)}")
        return None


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

    st.title("📄 AI Resume Parser")

    # ---------------------------
    # SIDEBAR: MODEL SELECTION
    # ---------------------------
    st.sidebar.header("⚙️ Settings")
    
    model_choice = st.sidebar.radio(
        "Select AI Model:",
        options=["🌐 Gemini 2.0 Flash (API)", "🦙 LLaMA 2 7B (Local)"],
        index=0
    )

    # Show model info
    if "Gemini" in model_choice:
        st.sidebar.info("☁️ Uses Google API (requires internet)")
        if not GOOGLE_API_KEY:
            st.sidebar.error("❌ GOOGLE_API_KEY not set in .env")
    else:
        st.sidebar.info("💻 Runs locally (no internet needed)")
        if not os.path.exists(LLAMA_MODEL_PATH):
            st.sidebar.error(f"❌ Model not found")

    # ---------------------------
    # MAIN CONTENT
    # ---------------------------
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

        st.subheader("📋 Resume Preview")
        st.text_area("Text", full_text[:4000], height=200)

        if st.button("🚀 Extract Data"):

            # Initialize selected LLM
            with st.spinner(f"Loading model..."):
                if "Gemini" in model_choice:
                    llm = get_gemini_llm()
                    if not llm:
                        st.error("❌ Gemini API key not configured")
                        return
                else:
                    llm = get_llama_llm()
                    if not llm:
                        st.error("❌ LLaMA model not found")
                        return

            try:
                with st.spinner("Extracting data..."):
                    formatted_prompt = prompt.format(text=full_text)

                    if "Gemini" in model_choice:
                        response = llm.invoke(formatted_prompt)
                        result_text = response.content
                    else:
                        result_text = llm.invoke(formatted_prompt)

                    # Extract JSON from response
                    json_text = extract_json_from_response(result_text)
                    
                    # Parse JSON
                    parsed = json.loads(json_text)

                    st.success("✅ Extraction Complete")
                    st.json(parsed)

            except json.JSONDecodeError:
                st.warning("⚠️ Model returned non-JSON. Raw output:")
                st.code(result_text)
                
                # Try to show extracted portion
                extracted = extract_json_from_response(result_text)
                if extracted != result_text:
                    st.info("Attempted JSON extraction:")
                    st.code(extracted)

            except Exception as e:
                st.error(f"❌ LLM Error: {str(e)}")


# ---------------------------
# RUN
# ---------------------------
if __name__ == "__main__":
    main()
