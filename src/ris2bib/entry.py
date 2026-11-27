from dataclasses import dataclass, field, fields
from enum import StrEnum, auto


class Type(StrEnum):
    def __str__(self):
        return str(self.value)

    Abstract = "Abstract"
    Audiovisual = auto()
    Ancient = auto()
    AggregatedDatabase = auto()
    Artwork = auto()
    Bill = auto()
    Blog = auto()
    Book = auto()
    Legal = auto()
    LegalCase = auto()
    BookSectionChapter = auto()
    Chart = auto()
    Classical = auto()
    ComputerProgram = auto()
    ConferenceProceedings = auto()
    ConferencePaper = auto()
    Catalog = auto()
    Data = auto()
    Database = auto()
    Dictionary = auto()
    ElectronicBook = auto()
    ElectronicBookChapter = auto()
    EditedBook = auto()
    ElectronicJournal = auto()
    Webpage = auto()
    Web = auto()
    Encyclopedia = auto()
    Equation = auto()
    Figure = auto()
    Generic = auto()
    Government = auto()
    Grant = auto()
    Hearing = auto()
    InternetCommunication = auto()
    InPressArticle = auto()
    Interview = auto()
    Journal = auto()
    LegalRule = auto()
    Manuscript = auto()
    Map = auto()
    Magazine = auto()
    Multimedia = auto()
    Film = auto()
    Online = auto()
    Music = auto()
    Newspaper = auto()
    Pamphlet = auto()
    Patent = auto()
    PersonalCommunication = auto()
    Podcast = auto()
    Press = auto()
    Report = auto()
    Serial = auto()
    Slide = auto()
    Sound = auto()
    Standard = auto()
    Statute = auto()
    Thesis = auto()
    Unenacted = auto()
    Unpublished = auto()
    Video = auto()
    Mastersthesis = auto()
    Phdthesis = auto()


Bibtex_Fieldnames = {
    "Pages": "pages",
    "Author": "author",
    "Date": "date",
    "PublicationYear": "year",
    "Title": "title",
    "SecondaryTitle": "journal",
    "Volume": "volume",
    "Number": "number",
    "Edition": "edition",
    "DOI": "doi",
    "URL": "url",
    "Identifier": "isbn",
    "Keywords": "keywords",
    "Notes": "notes",
    "Publisher": "publisher",
    "City": "address",
    "Abstract": "abstract",
}

Bibtex_EntryTypes = {
    Type.Journal: "article",
    Type.Book: "book",
    Type.Pamphlet: "booklet",
    Type.ConferencePaper: "inproceedings",
    Type.BookSectionChapter: "inbook",
    Type.BookSectionChapter: "incollection",
    Type.ComputerProgram: "manual",
    Type.Mastersthesis: "mastersthesis",
    Type.Phdthesis: "phdthesis",
    Type.Generic: "misc",
    Type.ConferenceProceedings: "proceedings",
    Type.Report: "techreport",
    Type.Unpublished: "unpublished",
    Type.Patent: "patent",
}


@dataclass
class Entry:
    Type: Type  # = Type.Generic
    Author: list[str]  # = field(default_factory=list)
    Pages: list[int]  # = field(default_factory=list)
    Date: str = ""
    PublicationYear: str = ""
    Title: str = ""
    SecondaryTitle: str = ""
    Volume: int = 0
    Number: int = 0
    Edition: int = 0
    DOI: str = 0
    URL: str = ""
    Publisher: str = ""
    City: str = ""
    Identifier: str = ""
    Keywords: str = ""
    Notes: str = ""
    Abstract: str = ""

    def to_bibtex(self):
        bibstr = "@" + Bibtex_EntryTypes[self.Type] + "{"
        bibstr += create_bibtex_key(self) + ","
        for field in fields(self):
            if field.name == "Type":
                continue

            try:
                value = getattr(self, field.name)
            except AttributeError:
                continue

            # if isinstance(value, list):
            if not value or value == 0:
                continue
            if field.name == "Pages":
                value = f"{value[0]}-{value[1]}"
            if field.name == "Author" and len(value) > 1:
                value = " and ".join(map(str, value))
            elif field.name == "Author":
                value = value[0]
            bibstr += f"\n  {Bibtex_Fieldnames[field.name]} = {{{value}}},"

            del field, value
        bibstr = bibstr.rstrip(",") + "\n}"
        return bibstr


@dataclass
class RISEntry(Entry):
    def convert(self):
        pass


@dataclass
class BibtexEntry(Entry):
    def convert(self):
        pass


def create_bibtex_key(entry: Entry):
    if len(entry.Author) > 1:
        author = entry.Author[0]
    else:
        author = entry.Author[0]
    author = author.split(", ")[0]
    year = entry.PublicationYear

    return author.lower() + str(year)
