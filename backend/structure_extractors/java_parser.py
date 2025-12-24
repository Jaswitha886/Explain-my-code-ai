import re

def extract_java_structure(code: str) -> dict:
    class_match = re.findall(r"class\s+(\w+)", code)
    methods = re.findall(r"\w+\s+\w+\s*\([^)]*\)", code)

    return {
        "language": "java",
        "class": class_match[0] if class_match else None,
        "methods": methods,
        "entry_point": "main(" in code
    }
