import ast
from pathlib import Path

class PythonParser:
    def parse_directory(self, directory: str) -> list:
        modules = []
        for fpath in sorted(Path(directory).rglob("*.py")):
            if "__pycache__" in str(fpath):
                continue
            try:
                module = self.parse_file(str(fpath))
                if module:
                    modules.append(module)
            except SyntaxError:
                pass
        return modules

    def parse_file(self, file_path: str) -> dict:
        source = open(file_path).read()
        tree = ast.parse(source)

        module = {
            "name": Path(file_path).stem,
            "path": file_path,
            "docstring": ast.get_docstring(tree) or "",
            "classes": [],
            "functions": [],
            "imports": [],
        }

        for node in ast.iter_child_nodes(tree):
            if isinstance(node, ast.ClassDef):
                module["classes"].append(self._parse_class(node))
            elif isinstance(node, ast.FunctionDef):
                module["functions"].append(self._parse_function(node))
            elif isinstance(node, (ast.Import, ast.ImportFrom)):
                module["imports"].append(self._parse_import(node))

        return module

    def _parse_class(self, node):
        cls = {
            "name": node.name,
            "docstring": ast.get_docstring(node) or "",
            "methods": [],
            "bases": [self._get_name(b) for b in node.bases],
        }
        for item in node.body:
            if isinstance(item, ast.FunctionDef):
                cls["methods"].append(self._parse_function(item))
        return cls

    def _parse_function(self, node):
        args = []
        for arg in node.args.args:
            annotation = ""
            if arg.annotation:
                annotation = f": {ast.dump(arg.annotation)}"
            args.append(arg.arg + annotation)

        return_annotation = ""
        if node.returns:
            return_annotation = f" -> {ast.dump(node.returns)}"

        return {
            "name": node.name,
            "docstring": ast.get_docstring(node) or "",
            "params": ", ".join(args),
            "return_annotation": return_annotation,
            "decorators": [self._get_name(d) for d in node.decorator_list],
            "is_private": node.name.startswith("_"),
        }

    def _parse_import(self, node):
        if isinstance(node, ast.Import):
            return ", ".join(a.name for a in node.names)
        else:
            names = ", ".join(a.name for a in node.names)
            return f"from {node.module} import {names}"

    def _get_name(self, node):
        if isinstance(node, ast.Name):
            return node.id
        if isinstance(node, ast.Attribute):
            return f"{self._get_name(node.value)}.{node.attr}"
        return ast.dump(node)
