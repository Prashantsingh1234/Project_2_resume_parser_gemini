# 📄 AI Resume Parser

An intelligent resume parsing application built with **Streamlit**, **LangChain**, and **Google Gemini AI**. Upload a resume in PDF, DOCX, or TXT format, and the AI will extract structured information like name, email, skills, experience, and more.

![AI Resume Parser Screenshot](assets/app_screenshot.png)

---

## 🚀 Features

- **Multi-format Support**: Upload resumes in PDF, DOCX, or TXT formats
- **AI-Powered Extraction**: Uses Google Gemini 2.0 Flash for intelligent parsing
- **Structured JSON Output**: Extracts data into a clean, organized JSON format
- **Real-time Preview**: View extracted text before processing
- **User-friendly Interface**: Clean Streamlit UI with drag-and-drop upload

---

## 🛠️ Tech Stack

| Technology | Purpose |
|------------|---------|
| **Streamlit** | Web application framework |
| **LangChain** | LLM orchestration and prompt management |
| **Google Gemini** | Large Language Model for text extraction |
| **PyPDF** | PDF document loading |
| **Docx2txt** | Word document loading |
| **Python-dotenv** | Environment variable management |

---

## 📁 Project Structure

```
project_2_resume_parser/
├── app.py              # Main Streamlit application
├── .env                # Environment variables (API keys)
├── requirements.txt    # Python dependencies
├── README.md           # Project documentation
├── assets/             # Screenshots and images
│   └── app_screenshot.png
└── venv/               # Virtual environment
```

---

## ⚙️ Installation & Setup

### 1. Clone or Download the Project

```bash
cd "d:\gen ai project\langchain projects\project_2_resume_parser"
```

### 2. Create Virtual Environment

```bash
python -m venv venv
```

### 3. Activate Virtual Environment

**Windows (PowerShell):**
```powershell
.\venv\Scripts\activate
```

**Windows (CMD):**
```cmd
venv\Scripts\activate
```

**Mac/Linux:**
```bash
source venv/bin/activate
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

### 5. Configure API Key

1. Get your API key from [Google AI Studio](https://aistudio.google.com/app/apikey)
2. Create/edit the `.env` file:

```env
GOOGLE_API_KEY=your_api_key_here
```

### 6. Run the Application

```bash
streamlit run app.py
```

The app will open at `http://localhost:8501`

---

## 🎯 How It Works

### Application Flow

```
┌─────────────────┐     ┌─────────────────┐     ┌─────────────────┐
│  Upload Resume  │ ──▶ │  Extract Text   │ ──▶ │  Send to LLM    │
│  (PDF/DOCX/TXT) │     │  (Document      │     │  (Gemini 2.0    │
│                 │     │   Loaders)      │     │   Flash)        │
└─────────────────┘     └─────────────────┘     └─────────────────┘
                                                        │
                                                        ▼
┌─────────────────┐     ┌─────────────────┐     ┌─────────────────┐
│  Display JSON   │ ◀── │  Parse Response │ ◀── │  LLM Extracts   │
│  in Streamlit   │     │  to JSON        │     │  Structured     │
│                 │     │                 │     │  Data           │
└─────────────────┘     └─────────────────┘     └─────────────────┘
```

### Step-by-Step Process

1. **File Upload**: User uploads a resume file through the Streamlit interface
2. **Document Loading**: LangChain's document loaders extract text from the file:
   - `PyPDFLoader` for PDF files
   - `Docx2txtLoader` for Word documents
   - `TextLoader` for plain text files
3. **Text Preview**: The extracted text is displayed for user review
4. **Prompt Engineering**: The text is formatted with a custom prompt template
5. **LLM Processing**: Google Gemini processes the prompt and extracts structured data
6. **JSON Output**: The response is parsed and displayed as formatted JSON

### Extracted Fields

The AI extracts the following information:

| Field | Description |
|-------|-------------|
| **Name** | Full name of the candidate |
| **Email** | Email address |
| **Phone** | Contact number |
| **LinkedIn** | LinkedIn profile URL |
| **Skills** | List of technical and soft skills |
| **Education** | Educational qualifications |
| **Experience** | Work experience history |
| **Projects** | Notable projects |
| **Certifications** | Professional certifications |
| **Languages** | Programming or spoken languages |

---

## 📝 Code Overview

### Main Components

#### 1. LLM Initialization
```python
llm = ChatGoogleGenerativeAI(
    model="gemini-2.0-flash",
    api_key=API_KEY,
    temperature=0.2
)
```

#### 2. Prompt Template
```python
PROMPT_TEMPLATE = """
You are an expert resume parser.
Extract data and return ONLY valid JSON:
{
  "Name": "...",
  "Email": "...",
  ...
}
Resume: {text}
"""
```

#### 3. Document Loader
```python
def load_resume_docs(uploaded_file):
    if suffix == "pdf":
        loader = PyPDFLoader(temp_path)
    elif suffix == "docx":
        loader = Docx2txtLoader(temp_path)
    elif suffix == "txt":
        loader = TextLoader(temp_path)
    return loader.load()
```

---

## 🔧 Troubleshooting

### Common Issues

| Issue | Solution |
|-------|----------|
| `API key not found` | Add `GOOGLE_API_KEY` to `.env` file |
| `Model not found` | Update to `gemini-2.0-flash` in app.py |
| `ModuleNotFoundError` | Run `pip install -r requirements.txt` |
| `File upload error` | Ensure file is PDF, DOCX, or TXT format |

---

## 📄 Requirements

```
streamlit
python-dotenv
langchain-google-genai
langchain-community
langchain
langchain-core
pypdf
docx2txt
```

---

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Commit your changes
4. Push to the branch
5. Open a Pull Request

---

## 📜 License

This project is open source and available under the MIT License.

---

## 👨‍💻 Author

**Prashant Kumar Singh**

- 📧 Email: pksingh994559@gmail.com
- 🔗 LinkedIn: [Profile](https://linkedin.com)
- 💻 GitHub: [Profile](https://github.com)

---

> Built with ❤️ using LangChain and Google Gemini AI
