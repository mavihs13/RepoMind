
from pathlib import Path

from langchain_chroma import Chroma
from langchain_core.documents import Document

from repomind.indexing.embedding_model import get_embedding_model


COLLECTION_NAME = "repomind_codebase"


def create_vector_store(
    documents: list[Document],
    persist_directory: str | Path = "data/chroma_db",
) -> Chroma:

    if not documents:
        raise ValueError("Cannot create a vector store with no documents.")

    embedding_model = get_embedding_model()

    vector_store = Chroma.from_documents(
        documents=documents,
        embedding=embedding_model,
        collection_name=COLLECTION_NAME,
        persist_directory=str(persist_directory),
    )

    return vector_store
