# 📄 AI Resume Parser

An intelligent resume parsing application built with **Streamlit**, **LangChain**, and **AI Models**. Upload a resume in PDF, DOCX, or TXT format, and the AI will extract structured information.

![AI Resume Parser Screenshot](assets/image.png)

![Model Selection Screenshot](assets/model_selection.png)

---

## 🚀 Features

- **Multi-format Support**: PDF, DOCX, TXT
- **Dual Model Support**: Choose between cloud API or local model
- **Structured JSON Output**: Clean, organized data extraction
- **Real-time Preview**: View extracted text before processing

---

## 🤖 Model Options

| Option | Model | Requirements |
|--------|-------|--------------|
| ☁️ **Cloud API** | Gemini 2.0 Flash | Google API Key + Internet |
| 💻 **Local** | LLaMA 2 7B | Downloaded model file (~7GB) |

---

## ⚙️ Installation

### 1. Clone & Setup

```bash
git clone https://github.com/Prashantsingh1234/Project_2_resume_parser_gemini.git
cd Project_2_resume_parser_gemini

python -m venv venv
.\venv\Scripts\activate  # Windows
pip install -r requirements.txt
```

### 2. Configure Environment

Create `.env` file:

```env
# For Gemini API (Cloud)
GOOGLE_API_KEY=your_google_api_key_here

# For LLaMA 2 (Local) - Optional
LLAMA_MODEL_PATH=D:\path\to\llama-2-7b-chat.ggmlv3.q8_0.bin
```

---

## 📥 Download LLaMA 2 Model (Optional)

To use the **local model** option, download the LLaMA 2 model:

### Option 1: Using Hugging Face CLI

```bash
# Install huggingface_hub
pip install huggingface_hub

# Download the model
huggingface-cli download TheBloke/Llama-2-7B-Chat-GGML llama-2-7b-chat.ggmlv3.q8_0.bin --local-dir ./models
```

### Option 2: Direct Download

1. Go to: [TheBloke/Llama-2-7B-Chat-GGML](https://huggingface.co/TheBloke/Llama-2-7B-Chat-GGML)
2. Download: `llama-2-7b-chat.ggmlv3.q8_0.bin` (~7GB)
### Option 3: Using Python

```python
from huggingface_hub import hf_hub_download

model_path = hf_hub_download(
    repo_id="TheBloke/Llama-2-7B-Chat-GGML",
    filename="llama-2-7b-chat.ggmlv3.q8_0.bin",
    local_dir="./models"
)
print(f"Model downloaded to: {model_path}")
```

After downloading, update `.env`:

```env
LLAMA_MODEL_PATH=./models/llama-2-7b-chat.ggmlv3.q8_0.bin
```

---

## ▶️ Run the App

```bash
streamlit run app.py
```

Open: [http://localhost:8501](http://localhost:8501)

---

## 🎯 How It Works

```
Upload Resume → Extract Text → Select Model → AI Extraction → JSON Output
     ↓              ↓              ↓              ↓             ↓
  PDF/DOCX      PyPDFLoader    Gemini API    LLM Process    Structured
   /TXT        Docx2txtLoader   or LLaMA      Prompt         Data
```

### Extracted Fields

| Field | Description |
|-------|-------------|
| Name | Full name |
| Email | Email address |
| Phone | Contact number |
| LinkedIn | Profile URL |
| Skills | Technical skills |
| Education | Qualifications |
| Experience | Work history |
| Projects | Notable projects |
| Certifications | Certifications |
| Languages | Languages |

---

## 🛠️ Tech Stack

- **Streamlit** - Web UI
- **LangChain** - LLM orchestration
- **Gemini API** - Cloud AI model
- **CTransformers** - Local LLaMA model
- **PyPDF / Docx2txt** - Document parsing

---

## 📁 Project Structure

```
project_2_resume_parser/
├── app.py              # Main application
├── .env                # API keys & model path
├── requirements.txt    # Dependencies
├── README.md           # Documentation
├── .gitignore          # Git ignore rules
├── assets/             # Screenshots
└── models/             # Local models (optional)
```

---

## 🔧 Troubleshooting

| Issue | Solution |
|-------|----------|
| API key not found | Add `GOOGLE_API_KEY` to `.env` |
| LLaMA model not found | Check `LLAMA_MODEL_PATH` in `.env` |
| Non-JSON output | Model may need retry, click again |
| Import errors | Run `pip install -r requirements.txt` |

---

## 👨‍💻 Author

**Prashant Kumar Singh**

- 📧 pksingh994559@gmail.com
- 🔗 [GitHub](https://github.com/Prashantsingh1234)

---

> Built with ❤️ using LangChain, Gemini AI & LLaMA 2
