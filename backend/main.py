from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

# Language detection
from .language_detector import detect_language

# Structure extractors
from .structure_extractors.python_parser import extract_python_structure
from .structure_extractors.c_parser import extract_c_structure
from .structure_extractors.java_parser import extract_java_structure

# Core modules
from .schemas import CodeExplainRequest, CodeExplainResponse
from .prompts import BEGINNER_PROMPT, MENTOR_PROMPT
from .llm import generate_explanation


app = FastAPI(title="Explain My Code AI")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.post("/explain", response_model=CodeExplainResponse)
def explain_code(request: CodeExplainRequest):
    # 1️⃣ Detect language
    language = detect_language(request.code)

    # 2️⃣ Extract structure
    if language == "python":
        structure = extract_python_structure(request.code)
    elif language == "c":
        structure = extract_c_structure(request.code)
    elif language == "java":
        structure = extract_java_structure(request.code)
    else:
        structure = {
            "language": "unknown",
            "note": "Could not reliably detect language"
        }

    # 3️⃣ Choose explanation mode
    prompt_template = MENTOR_PROMPT if request.mode == "mentor" else BEGINNER_PROMPT

    # 4️⃣ Build prompt
    final_prompt = prompt_template.format(
        code=request.code,
        structure=structure
    )

    # 5️⃣ Generate explanation
    explanation = generate_explanation(final_prompt)

    return CodeExplainResponse(
        explanation=explanation,
        language=language
    )
