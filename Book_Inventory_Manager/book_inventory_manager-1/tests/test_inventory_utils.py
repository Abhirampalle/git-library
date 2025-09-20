from inventory_utils import add_book, search_book, delete_book, generate_report

def test_add_book():
    book = ["Test Title", "Test Author", "1234567890", "9.99", "Available"]
    add_book(book)
    assert search_book("Test Title") is not None

def test_search_book():
    results = search_book("Test Title")
    assert len(results) > 0
    assert results[0][0] == "Test Title"

def test_delete_book():
    delete_book("1234567890")
    results = search_book("Test Title")
    assert len(results) == 0

def test_generate_report():
    report = generate_report()
    assert isinstance(report, list)
    assert len(report) > 0  