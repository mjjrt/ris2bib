# RIS to BIBTEX file conversion

This repository contains a program meant to convert RIS files to the BIBTEX format.

**THIS IS WORK IN PROGRESS. THE PROGRAM IS NOT YET COMPLETE, DOES NOT RETURN CORRECT FORMATS, AND IS NOT FULLY TESTED.**

**BE PATIENT**

This is mostly hand-coded, with no LLM involved (except for debugging, let's be honest). Thus, this will take a bit longer.

## Installation

This program uses `uv` for dependency management. It can be obtained from the `uv` site: https://docs.astral.sh/uv/.

```
git clone https://github.com/mjjrt/ris2bib
cd ris2bib

uv sync
uv run src/main.py

# or build a standalone executable
uv run --with pyinstaller pyinstaller ris2bib.spec
```

PyInstaller creates a standalone executable in `dist/ris2bib.exe` on Windows
(`dist/ris2bib` on macOS and Linux). The executable targets the operating
system and architecture used for the build.

## Use

```
uv run src/main.py -i tests/test.ris -v -o out.bib
```
