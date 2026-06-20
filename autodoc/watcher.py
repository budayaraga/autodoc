import time
from pathlib import Path
from watchdog.observers import Observer
from watchdog.events import FileSystemEventHandler
from autodoc.parser import PythonParser
from autodoc.generator import MarkdownGenerator

class DocWatcher:
    def __init__(self, source_dir, output_dir):
        self.source_dir = source_dir
        self.output_dir = output_dir
        self.parser = PythonParser()
        self.generator = MarkdownGenerator()

    def run(self):
        observer = Observer()
        observer.schedule(Handler(self), self.source_dir, recursive=True)
        observer.start()
        try:
            while True:
                time.sleep(1)
        except KeyboardInterrupt:
            observer.stop()
        observer.join()

class Handler(FileSystemEventHandler):
    def __init__(self, watcher):
        self.watcher = watcher

    def on_modified(self, event):
        if event.src_path.endswith(".py"):
            modules = self.watcher.parser.parse_directory(self.watcher.source_dir)
            self.watcher.generator.generate(modules, Path(self.watcher.output_dir))
