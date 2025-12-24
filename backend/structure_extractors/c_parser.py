import re

def extract_c_structure(code: str) -> dict:
    includes = re.findall(r"#include\s*<.*?>", code)
    functions = re.findall(r"\w+\s+\w+\s*\([^)]*\)", code)

    return {
        "language": "c",
        "includes": includes,
        "functions": functions,
        "entry_point": "main(" in code
    }
