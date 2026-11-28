from ris2bib.loader import Loader
from ris2bib.parser import Parser
from ris2bib.bibwriter import BibWriter

from ris2bib.util import RIS_FieldToReference

import argparse


def main(args):
    l = Loader(str(args.input_file))
    l.read()

    p = Parser(l.get_filecontent())
    p._create_tree()

    if args.verbosity:
        for e in p.getEntries():
            print(e.to_bibtex())

    if args.out_file:
        b = BibWriter(str(args.out_file))
        b.write(p.getEntries())


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "-v",
        "--verbosity",
        help="increase Verbosity of the output",
        action="store_true",
    )
    parser.add_argument("-i", "--input_file", help="Input file path")
    parser.add_argument("-o", "--out_file", help="Output file path")
    args = parser.parse_args()

    if args.input_file is None:
        print(f"Usage: ris2bib -i <input_file> -o <output_file>")
        exit(-1)
    main(args)
