from pathlib import Path

from .entry import Entry


class BibWriter:
    def __init__(self, filename: Path | str):
        if isinstance(filename, Path):
            self.filename = filename
        elif isinstance(filename, str):
            self.filename = Path(filename)
        else:
            self.filename = Path("")

    def write(self, entries: list[Entry]):
        self._write_to_file(entries)

    def _write_to_file(self, entries: list[Entry]):
        with open(self.filename, "w") as f:
            for entry in entries:
                bibtex = entry.to_bibtex()
                f.writelines(bibtex)
                f.write("\n\n")
