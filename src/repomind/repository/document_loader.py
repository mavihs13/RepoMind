
from pathlib import Path

from langchain_community.document_loaders import TextLoader
from langchain_core.documents import Document


def load_documents(
    repository_root: str | Path,
    file_paths: list[Path],
) -> list[Document]:

    root_path = Path(repository_root).resolve()

    documents = []

    for relative_path in file_paths:

        full_path = (root_path / relative_path).resolve()

        # Prevent loading files outside the repository.
        try:
            full_path.relative_to(root_path)
        except ValueError:
            raise ValueError(
                f"File is outside the repository: {relative_path}"
            )

        # Read the source file using LangChain.
        loader = TextLoader(
            str(full_path),
            encoding="utf-8",
        )

        loaded_documents = loader.load()

        for document in loaded_documents:

            # Add useful repository information.
            document.metadata["source"] = relative_path.as_posix()
            document.metadata["file_name"] = relative_path.name
            document.metadata["extension"] = relative_path.suffix.lower()

            documents.append(document)

    return documents
