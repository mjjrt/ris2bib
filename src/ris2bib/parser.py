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
                print("New Entry")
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
            if left == "PY":
                entry.PublicationYear = int(rest)
            if left in ["TI", "T1"]:
                entry.Title = rest
            if left == "T2":
                entry.SecondaryTitle = rest
            if left in ["SP", "EP"]:
                if not hasattr(entry, "Pages") or not entry.Pages:
                    entry.Pages = []
                entry.Pages.append(int(rest))
            if left in ["JO"]:
                entry.SecondaryTitle = rest
            if left in ["IS", "M1"]:
                entry.Number = int(rest)

            if left == "VL":
                entry.Volume = int(rest)

    def getEntries(self):
        return self.entries
