import ast

def generate_mermaid(input_file, output_file="output.mmd"):
    code = open(input_file).read()
    tree = ast.parse(code)

    imports = []
    classes = []
    functions = []

    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            name = node.names[0].name
            imports.append(f'Import_{name}["import {name}"]')

        elif isinstance(node, ast.ImportFrom):
            module = node.module
            name = node.names[0].name
            imports.append(f'Import_{module}_{name}["from {module} import {name}"]')

        elif isinstance(node, ast.ClassDef):
            classes.append(f'Class_{node.name}["class {node.name}"]')

        elif isinstance(node, ast.FunctionDef):
            functions.append(f'Func_{node.name}["def {node.name}()"]')

    # Build mermaid content
    mermaid = ["graph TD", "  File[\"Python File\"]"]

    for item in imports:
        mermaid.append(f"  File --> {item}")

    for item in classes:
        mermaid.append(f"  File --> {item}")

    for item in functions:
        mermaid.append(f"  File --> {item}")

    # save to file
    with open(output_file, "w") as f:
        f.write("\n".join(mermaid))

    print(f"Mermaid diagram saved to {output_file}")


# Example usage:
generate_mermaid("example.py")
