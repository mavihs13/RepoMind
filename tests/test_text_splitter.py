
from langchain_core.documents import Document

from repomind.indexing.text_splitter import split_documents


def test_split_documents():

    document = Document(
        page_content=(
            "This is a sample paragraph about Python. " * 50
        ),
        metadata={
            "source": "example.py",
            "extension": ".py",
        },
    )

    chunks = split_documents([document])

    assert len(chunks) > 1

    for chunk in chunks:
        assert len(chunk.page_content) <= 500
        assert chunk.metadata["source"] == "example.py"
