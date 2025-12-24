import ast

def extract_python_structure(code: str) -> dict:
    try:
        tree = ast.parse(code)
    except SyntaxError:
        return {
            "language": "python",
            "functions": [],
            "classes": [],
            "imports": [],
            "entry_point": False
        }

    functions = []
    classes = []
    imports = []
    entry_point = False

    for node in ast.walk(tree):
        if isinstance(node, ast.FunctionDef):
            functions.append(node.name)

        elif isinstance(node, ast.ClassDef):
            classes.append(node.name)

        elif isinstance(node, ast.Import):
            for alias in node.names:
                imports.append(alias.name)

        elif isinstance(node, ast.ImportFrom):
            imports.append(node.module)

        elif isinstance(node, ast.If):
            if isinstance(node.test, ast.Compare):
                if getattr(node.test.left, "id", None) == "__name__":
                    entry_point = True

    return {
        "language": "python",
        "functions": functions,
        "classes": classes,
        "imports": imports,
        "entry_point": entry_point
    }
