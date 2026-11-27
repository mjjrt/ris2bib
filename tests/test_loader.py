import pytest
from ris2bib.loader import Loader


def test_Loader_init():
    l = Loader("./test.ris")

    # assert l.file == "../test.ris"
    assert l.lines == []


def test_Loader_load():
    l = Loader("./test.ris")
    l._load()


def test_Loader_tree():
    l = Loader("./test.ris")
    l._load()
    l._create_tree()


def test_Loader():
    pass
