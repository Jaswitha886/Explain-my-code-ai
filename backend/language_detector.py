def detect_language(code: str) -> str:
    code_lower = code.lower()

    if "def " in code_lower or "import " in code_lower:
        return "python"

    if "#include" in code_lower:
        return "c"

    if "public static void main" in code_lower or "class " in code_lower:
        return "java"

    return "unknown"
