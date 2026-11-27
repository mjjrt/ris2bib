import os
import sys
from pathlib import Path

from .entry import Entry


class Loader:
    def __init__(self, file: Path | str):
        self.file: Path
        if isinstance(file, Path):
            self.file = file
        elif isinstance(file, str):
            self.file = Path(file)

        self.lines: list[str] = []

        self.file_read: bool = False

    def read(self):
        if not self.file_read:
            self._load()
            self._strip_newline()

    def get_filecontent(self):
        return self.lines

    def _load(self):
        try:
            os.path.exists(self.file)

        except FileNotFoundError:
            print(f"File {self.file} not found")
            return

        with open(self.file, "r+", encoding="utf-8") as f:
            self.lines = f.readlines()
        self.file_read = True

    def _strip_newline(self):
        if self.file_read is False:
            self._load()
        self.lines = [line.rstrip("\r\n") for line in self.lines if line.strip()]
