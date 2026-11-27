from ris2bib.entry import Type
from ris2bib.parser import Parser


def test_parser_init_stores_content_and_starts_with_no_entries():
    content = ["TY  - JOUR", "ER  - "]

    parser = Parser(content)

    assert parser.content == content
    assert parser.getEntries() == []


def test_parser_create_tree_parses_fields_and_separates_entries():
    content = [
        "TY  - JOUR",
        "AU  - Doe, Jane",
        "AU  - Smith, John",
        "PY  - 2025",
        "DA  - March",
        "TI  - First title",
        "T2  - First journal",
        "SP  - 101",
        "EP  - 115",
        "VL  - 14",
        "IS  - 2",
        "DOI  - 10.1000/example",
        "KW  - Testing",
        "AB  - First abstract",
        "ER  - ",
        "TY  - BOOK",
        "A1  - Roe, Alex",
        "Y1  - 2024",
        "T1  - Second title",
        "PB  - Example Press",
        "CY  - Example City",
        "SN  - 978-0-00-000000-0",
        "ER  - ",
    ]
    parser = Parser(content)

    parser._create_tree()

    journal, book = parser.getEntries()
    assert journal.Type == Type.Journal
    assert journal.Author == ["Doe, Jane", "Smith, John"]
    assert journal.PublicationYear == 2025
    assert journal.Date == "March"
    assert journal.Title == "First title"
    assert journal.SecondaryTitle == "First journal"
    assert journal.Pages == [101, 115]
    assert journal.Volume == 14
    assert journal.Number == 2
    assert journal.DOI == "10.1000/example"
    assert journal.Keywords == "Testing"
    assert journal.Abstract == "First abstract"

    assert book.Type == Type.Book
    assert book.Author == ["Roe, Alex"]
    assert book.PublicationYear == 2024
    assert book.Title == "Second title"
    assert book.Publisher == "Example Press"
    assert book.City == "Example City"
    assert book.Identifier == "978-0-00-000000-0"
