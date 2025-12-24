import ast

def extract_code_structure(code: str) -> dict:
    try:
        tree = ast.parse(code)
    except SyntaxError:
        return {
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
            if (
                isinstance(node.test, ast.Compare)
                and isinstance(node.test.left, ast.Name)
                and node.test.left.id == "__name__"
            ):
                entry_point = True

    return {
        "functions": functions,
        "classes": classes,
        "imports": imports,
        "entry_point": entry_point
    }
