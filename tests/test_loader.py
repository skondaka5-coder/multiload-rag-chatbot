from utils.loader import load_pdf


def test_load_pdf_exists():
    assert callable(load_pdf)
