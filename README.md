# RIS to BIBTEX file conversion

This repository contains a program meant to convert RIS files to the BIBTEX format.

**THIS IS WORK IN PROGRESS. THE PROGRAM IS NOT YET COMPLETE, DOES NOT RETURN CORRECT FORMATS, AND IS NOT FULLY TESTED.**

**BE PATIENT**

## Installation

This program uses `uv` for dependency management. It can be obtained from the `uv` site: https://docs.astral.sh/uv/.

```
git clone https://github.com/mjjrt/ris2bib
cd ris2bib

uv sync
uv run src/main.py

# or if building executable
uv build
```
