from ris2bib.loader import Loader
from ris2bib.parser import Parser

from ris2bib.util import RIS_FieldToReference


def main():
    l = Loader("./tests/test.ris")
    l.read()

    p = Parser(l.get_filecontent())
    p._create_tree()
    e = p.getEntries()
    print(e[0].to_bibtex())
    print(e[1].to_bibtex())


if __name__ == "__main__":
    main()
