
from pathlib import Path

from repomind.repository.scanner import scan_repository
from repomind.repository.document_loader import load_documents

from repomind.indexing.text_splitter import split_documents
from repomind.indexing.vector_store import create_vector_store


def index_repository(repository_path: str | Path):

    repository_root = Path(repository_path).resolve()

    print("\n[1] Scanning repository...")

    file_paths = scan_repository(repository_root)

    print(f"Discovered {len(file_paths)} source files.")

    if not file_paths:
        print("No supported source files found.")
        return None

    print("\n[2] Loading documents...")

    documents = load_documents(
        repository_root,
        file_paths,
    )

    print(f"Loaded {len(documents)} documents.")

    print("\n[3] Splitting documents into chunks...")

    chunks = split_documents(documents)

    print(f"Created {len(chunks)} chunks.")

    print("\n[4] Creating vector store...")

    vector_store = create_vector_store(
        chunks,
        persist_directory=(
            Path("data") / "chroma_db" / "repo_mind"
        ),
    )

    print("Vector database created successfully.")

    return vector_store
