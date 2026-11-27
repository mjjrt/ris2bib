from .entry import Entry
from .util import RIS_FieldToReference


class Parser:
    def __init__(self, filecontent: list[str]):
        self.entries: list[Entry] = []

        self.content: list[str] = filecontent

    def _create_tree(self):
        newentry_started = False
        entry: Entry = Entry.__new__(Entry)
        for line in self.content:
            left, rest = line.split("  - ")
            # handle entry start and end
            if left == "TY":
                newentry_started = True

                try:
                    entry.Type = RIS_FieldToReference[rest.strip(" ")]
                except KeyError:
                    print(f"Key {rest} not found")
                continue

            elif left == "ER" and newentry_started:
                newentry_started = False
                self.entries.append(entry)
                entry = Entry.__new__(Entry)
                continue

            # parse the entries
            if left == "DA":
                entry.Date = rest
            if left in ["AU", "A1", "A2", "A3", "A4"]:
                if not hasattr(entry, "Author") or not entry.Author:
                    entry.Author = []
                entry.Author.append(rest)
            if left in ["ET"]:
                entry.Edition = int(rest)
            if left in ["PY", "Y1"]:
                entry.PublicationYear = int(rest)
            if left in ["TI", "T1"]:
                entry.Title = rest
            if left in ["T2", "JO"]:
                entry.SecondaryTitle = rest
            if left in ["SP", "EP"]:
                if not hasattr(entry, "Pages") or not entry.Pages:
                    entry.Pages = []
                entry.Pages.append(int(rest))
            if left in ["IS", "M1"]:
                entry.Number = int(rest)
            if left == "VL":
                entry.Volume = int(rest)
            if left in ["DI", "DO", "DOI"]:
                entry.DOI = rest
            if left in ["SN"]:
                entry.Identifier = rest
            if left in ["PB"]:
                entry.Publisher = rest
            if left in ["K1", "KW"]:
                entry.Keywords = rest
            if left in ["CY"]:
                entry.City = rest
            if left in ["AB", "N2"]:
                entry.Abstract = rest

    def getEntries(self):
        return self.entries
