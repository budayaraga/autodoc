from pathlib import Path
from datetime import datetime

class MarkdownGenerator:
    def generate(self, modules: list, output_dir: Path) -> list:
        files = []
        # Index page
        index = ["# API Documentation\n", f"*Generated: {datetime.now().strftime('%Y-%m-%d %H:%M')}*\n\n"]
        index.append("## Modules\n\n")
        for m in modules:
            link = m["name"].replace(".", "_")
            index.append(f"- [{m['name']}]({link}.md)\n")
            # Per-module page
            lines = [f"# {m['name']}\n\n"]
            if m["docstring"]:
                lines.append(f"> {m['docstring']}\n\n")
            lines.append(f"*Source: `{m['path']}`}*\n\n")
            if m["classes"]:
                lines.append("## Classes\n\n")
                for cls in m["classes"]:
                    lines.append(f"### class `{cls['name']}`\n\n")
                    if cls["docstring"]:
                        lines.append(f"{cls['docstring']}\n\n")
                    for method in cls["methods"]:
                        if not method["is_private"]:
                            lines.append(f"- `{method['name']}({method['params']})` — {method['docstring'][:80]}\n")
                    lines.append("\n")
            if m["functions"]:
                lines.append("## Functions\n\n")
                for func in m["functions"]:
                    if not func["is_private"]:
                        lines.append(f"### `{func['name']}({func['params']})`\n\n")
                        if func["docstring"]:
                            lines.append(f"{func['docstring']}\n\n")
            fpath = output_dir / f"{link}.md"
            fpath.write_text("".join(lines))
            files.append(str(fpath))

        idx_path = output_dir / "index.md"
        idx_path.write_text("".join(index))
        files.append(str(idx_path))
        return files

class HTMLGenerator:
    def generate(self, modules: list, output_dir: Path) -> list:
        md_gen = MarkdownGenerator()
        md_files = md_gen.generate(modules, output_dir)
        # Simple wrap in HTML
        html_files = []
        for f in md_files:
            content = Path(f).read_text()
            html = f"<html><head><title>Docs</title></head><body><pre>{content}</pre></body></html>"
            html_path = Path(f).with_suffix(".html")
            html_path.write_text(html)
            html_files.append(str(html_path))
        return html_files
