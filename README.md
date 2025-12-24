# Explain My Code AI

An AI-powered developer assistant that explains code the way a **senior software engineer** would — focusing not just on *what* the code does, but *why* it is written that way and how it can be improved.

This project demonstrates **backend-driven AI architecture**, **multi-language support**, and **controlled LLM prompting** using a clean, minimal frontend.

---

## 🚀 Features

- 🔍 **Automatic Language Detection**
- 🧠 **Language-Aware Code Understanding**
- 🎓 **Beginner Mode & Mentor Mode**
- 🖥️ **Modern, Minimal Frontend UI**
- 🔒 **Strict API Schema Validation**
- ⚙️ **Local LLM Integration (Ollama)**

---

## 🧠 Supported Languages

| Language | Parsing Strategy |
|--------|------------------|
| Python | AST-based parsing |
| C | Heuristic-based parsing |
| Java | Heuristic-based parsing |

The architecture is extensible and designed to support additional languages with minimal changes.

---

## 🏗️ System Architecture

Frontend (HTML + JS)
|
v
FastAPI Backend
|
├── Language Detection
├── Language-Specific Structure Extraction
├── Prompt Engineering (Beginner / Mentor)
└── Local LLM (Ollama)


---

## 📁 Project Structure

explain-my-code-ai/
│
├── backend/
│ ├── main.py
│ ├── schemas.py
│ ├── language_detector.py
│ ├── prompts.py
│ ├── llm.py
│ ├── structure_extractors/
│ │ ├── python_parser.py
│ │ ├── c_parser.py
│ │ └── java_parser.py
│
├── frontend/
│ └── index.html
│
└── README.md


---

## 🧩 How It Works

1. The user pastes code into the frontend.
2. The backend automatically detects the programming language.
3. A language-specific structure extractor analyzes the code.
4. The extracted structure is injected into a controlled LLM prompt.
5. The LLM generates a structured explanation based on the selected mode.
6. The frontend displays both the explanation and the detected language.

---

## 🎯 Explanation Modes

### Beginner Mode
- Simple, step-by-step explanation
- Focus on readability and understanding
- Minimal jargon

### Mentor Mode
- Design reasoning and intent
- Potential issues and risks
- Suggested improvements
- Interview-style questions

---

## ▶️ Running the Project

### Prerequisites
- Python 3.9+
- Ollama installed and running
- Model pulled (example: `llama3.2`)

---

### Backend Setup

```bash
python -m venv .venv
source .venv/bin/activate   # Windows: .venv\Scripts\activate

pip install fastapi uvicorn pydantic ollama

uvicorn backend.main:app --reload
``` 
Backend will be available at: `http://127.0.0.1:8000/docs`

### Frontend Setup

```bash 
cd frontend
python -m http.server 5500
```
Open in browser: `http://localhost:5500 `

---

## 🧪 Testing

- API testing via FastAPI Swagger UI
- End-to-end testing via frontend
- Strict request/response validation using Pydantic schemas

---

## 🎓 Design Decisions

- *Backend*-first architecture to ensure scalability
- *Language detection over manual selection* to reduce user friction
- *Structured prompts* to minimize hallucinations
- *Lightweight frontend* to emphasize AI reasoning and system design

---

## ✅ Conclusion

This project demonstrates how *AI-assisted developer tools* can be built with a strong emphasis on *system design, clarity, and scalability,* rather than relying solely on large language models.

By combining *language detection, language-aware code structure analysis, and carefully controlled prompt engineering,* the system delivers explanations that are structured, contextual, and aligned with real-world software engineering practices.

The backend-first architecture ensures that the solution is *extensible across programming languages,* while the minimal yet intentional frontend design focuses on *transparency and user trust*. Running entirely on a local LLM further highlights the feasibility of building capable AI systems without cloud dependencies.

Overall, this project reflects a practical approach to AI engineering — prioritizing understanding over automation, design over shortcuts, and scalability over one-off demos.