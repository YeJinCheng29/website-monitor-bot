from app.services.scan_service import extract_title

def test_extract_title_success():

    html = """
    <html>
        <head>
            <title>Example Domain</title>
        </head>
        <body></body>
    </html>
    """
    result = extract_title(html)
    assert result == "Example Domain"

def test_extract_title_missing_title():
    html = """
    <html>
        <head></head>
        <body></body>
    </html>
    """
    result = extract_title(html)
    assert result is None

def test_extract_title_empty():
    html = """
    <html>
        <head>
            <title>   </title>
        </head>
        <body></body>
    </html>
    """
    result = extract_title(html)
    assert result is None