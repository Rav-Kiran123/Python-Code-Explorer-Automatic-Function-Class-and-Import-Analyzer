# Code Explorer — Python AST Analyzer

This project analyzes Python code using the built-in Abstract Syntax Tree (AST) module.  
It extracts:
- All functions
- All classes
- All imports
- A call graph showing which function calls which

Outputs:
- `entities.json`
- `call_graph.mmd` (Mermaid diagram)

---

# How It Works

### 1. Parse Python files
AST converts code into a tree of nodes like FunctionDef, ClassDef, Call, Import.

### 2. Extract entities
I walk the AST and collect:
- `FunctionDef` → functions
- `ClassDef` → classes
- `Import` / `ImportFrom` → imports

### 3. Build Call Graph
A custom visitor tracks which function we are inside and records all calls.

### 4. Export results
- JSON for structured data
- Mermaid graph for visualization

---

# Learning Journey (Important for presentation)

### Day 1 — Understanding AST
Learned how `ast.parse()` converts code to a tree and how to walk nodes.

### Day 2 — Extracting functions, classes, imports
Built extraction logic; learned about `ast.Import` vs `ast.ImportFrom`.

### Day 3 — Call Graph
Created a visitor to track function → function calls.

### Day 4 — Output Formats
Learned Mermaid diagram syntax and JSON export.

---

# Run the tool

```bash
python analyzer.py path/to/python/project
