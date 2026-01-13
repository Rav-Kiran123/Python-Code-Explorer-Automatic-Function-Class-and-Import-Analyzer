# Code Explorer — Python AST Analyzer

This project reads a Python file and finds all the important parts of the code, such as functions, classes, and imports. It also creates a call graph to show which functions call which other functions. It uses Python’s built-in AST (Abstract Syntax Tree) module to analyze code safely without running it.

---

## Features

- Extracts all functions in a file  
- Extracts all classes in a file  
- Extracts all imports in a file  
- Generates a call graph of function calls  
- Outputs:
  - `entities.json` → list of functions, classes, and imports  
  - `call_graph.mmd` → Mermaid diagram for visualization  

---

## How It Works

1. **Parse Python files**  
   Converts code into a tree using `ast.parse()`.  

2. **Extract entities**  
   Walks the tree to find functions (`FunctionDef`), classes (`ClassDef`), and imports (`Import` / `ImportFrom`).  

3. **Build Call Graph**  
   Tracks which function calls which other functions.  

4. **Export Results**  
   Saves the data as JSON and Mermaid diagram files.  
---

## How to Run

```bash
python analyzer.py path/to/your/python/project


