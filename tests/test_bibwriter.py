from pathlib import Path

import pytest

from ris2bib.bibwriter import BibWriter
from ris2bib.entry import Entry, Type


@pytest.mark.parametrize("filename_type", [Path, str])
def test_bibwriter_init_accepts_path_and_string(tmp_path, filename_type):
    filename = tmp_path / "references.bib"

    writer = BibWriter(filename_type(filename))

    assert writer.filename == filename


def test_bibwriter_write_formats_entries_and_overwrites_file(tmp_path):
    filename = tmp_path / "references.bib"
    filename.write_text("old contents")
    writer = BibWriter(filename)
    entries = [
        Entry(
            Type.Journal,
            Author=["Doe, Jane"],
            PublicationYear="2025",
            Title="First title",
            Pages=[123, 345],
        ),
        Entry(
            Type.Book,
            Author=["Smith, John"],
            PublicationYear="2024",
            Title="Second title",
            Pages=[],
        ),
    ]

    writer.write(entries)

    assert filename.read_text() == (
        "@article{doe2025,\n"
        "  author = {Doe, Jane},\n"
        "  pages = {123-345},\n"
        "  year = {2025},\n"
        "  title = {First title}\n"
        "}\n\n"
        "@book{smith2024,\n"
        "  author = {Smith, John},\n"
        "  year = {2024},\n"
        "  title = {Second title}\n"
        "}\n\n"
    )


def test_bibwriter_write_empty_entries_creates_empty_file(tmp_path):
    filename = tmp_path / "references.bib"

    BibWriter(filename).write([])

    assert filename.read_text() == ""
