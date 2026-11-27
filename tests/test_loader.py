import pytest

from pathlib import Path

from ris2bib.loader import Loader

_TESTFILE = Path("./tests/test.ris")


def test_Loader_init():
    l = Loader(_TESTFILE)

    assert l.file == _TESTFILE
    assert l.lines == []


def test_Loader_initOnEmptyFile():
    with pytest.raises(FileNotFoundError):
        l = Loader("tests/nonsense.ris")
        l.read()


def test_Loader_load():
    l = Loader(_TESTFILE)
    l._load()
    assert l.file_read == True
    assert l.lines


def test_Loader_read():
    l = Loader(_TESTFILE)
    l.read()
    assert l.file_read == True
    assert l.lines
    assert len(l.lines) == 55 - 3


def test_Loader_filecontent():
    l = Loader(_TESTFILE)
    l.read()
    tmp = l.get_filecontent()
    assert l.lines == tmp


# def test_Loader():
#     pass
