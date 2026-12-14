
from pathlib import Path

from repomind.repository.scanner import scan_repository
from repomind.repository.document_loader import load_documents


def test_load_documents(tmp_path):

    # Create a temporary repository.
    (tmp_path / "main.py").write_text(
        "def greet():\n    return 'Hello'",
        encoding="utf-8",
    )

    (tmp_path / "app.js").write_text(
        "function hello() { return 'Hi'; }",
        encoding="utf-8",
    )

    # Step 1: Discover source files.
    file_paths = scan_repository(str(tmp_path))

    # Step 2: Load discovered files.
    documents = load_documents(tmp_path, file_paths)

    # Verify the results.
    assert len(documents) == 2

    assert documents[0].metadata["source"] == "app.js"
    assert documents[1].metadata["source"] == "main.py"

    assert "def greet()" in documents[1].page_content
