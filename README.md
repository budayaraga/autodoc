# AutoDoc 📖

Auto-generate documentation from source code — docstrings, function signatures, module structure.

## Features
- Parse Python source files for docstrings and signatures
- Generate Markdown documentation
- Module, class, and function hierarchy
- Type hint extraction
- Table of contents generation
- Watch mode for live regeneration
- Customizable templates

## Installation
```bash
pip install -r requirements.txt
```

## Usage
```bash
autodoc generate ./src --output ./docs           # Generate docs for source dir
autodoc generate ./src --format markdown          # Markdown output
autodoc generate ./src --format html              # HTML output
autodoc watch ./src --output ./docs               # Auto-regenerate on changes
autodoc inspect ./src/my_module.py                # Show parsed structure
```

## License
MIT
