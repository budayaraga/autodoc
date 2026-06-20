import click
from pathlib import Path
from autodoc.parser import PythonParser
from autodoc.generator import MarkdownGenerator, HTMLGenerator
from autodoc.watcher import DocWatcher
from rich.console import Console
from rich.tree import Tree

console = Console()

@click.group()
def cli():
    """AutoDoc - Auto-generate documentation from source code"""
    pass

@cli.command()
@click.argument("source_dir", type=click.Path(exists=True))
@click.option("--output", "-o", default="./docs", help="Output directory")
@click.option("--format", "fmt", type=click.Choice(["markdown", "html"]), default="markdown")
def generate(source_dir, output, fmt):
    """Generate documentation from source code"""
    parser = PythonParser()
    modules = parser.parse_directory(source_dir)

    if fmt == "markdown":
        gen = MarkdownGenerator()
    else:
        gen = HTMLGenerator()

    output_path = Path(output)
    output_path.mkdir(parents=True, exist_ok=True)
    files = gen.generate(modules, output_path)

    console.print(f"[green]\u2705 Generated {len(files)} doc files in {output}/[/]")

@cli.command()
@click.argument("source_dir", type=click.Path(exists=True))
@click.option("--output", "-o", default="./docs")
def watch(source_dir, output):
    """Watch source dir and regenerate docs on changes"""
    console.print(f"[dim]Watching {source_dir}... Ctrl+C to stop[/]")
    w = DocWatcher(source_dir, output)
    w.run()

@cli.command()
@click.argument("file", type=click.Path(exists=True))
def inspect(file):
    """Show parsed structure of a file"""
    parser = PythonParser()
    module = parser.parse_file(file)

    tree = Tree(f"\U0001f4c4 {module['name']}")
    for cls in module.get("classes", []):
        cls_node = tree.add(f"[bold cyan]class {cls['name']}[/]")
        for method in cls.get("methods", []):
            cls_node.add(f"[green]{method['name']}({method['params']})[/]")
    for func in module.get("functions", []):
        tree.add(f"[yellow]def {func['name']}({func['params']})[/]")
    console.print(tree)

if __name__ == "__main__":
    cli()
