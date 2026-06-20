from autodoc.parser import PythonParser

def test_parse_simple_module(tmp_path):
    src = tmp_path / "example.py"
    src.write_text('''"""Example module."""

class MyClass:
    """A sample class."""
    def method(self, x):
        """Do something."""
        return x

def helper():
    """A helper function."""
    pass
''')
    parser = PythonParser()
    module = parser.parse_file(str(src))
    assert module["name"] == "example"
    assert len(module["classes"]) == 1
    assert module["classes"][0]["name"] == "MyClass"
    assert len(module["functions"]) == 1
    assert module["functions"][0]["name"] == "helper"
