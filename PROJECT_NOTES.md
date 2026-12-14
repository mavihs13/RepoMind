# RepoMind Project Notes

## Purpose

RepoMind is a local Python codebase assistant prototype. It indexes source files
from a repository and stores their text as vector embeddings in a local Chroma
database. The current implementation provides repository indexing and similarity
storage, but it does not yet implement a conversational answer or retrieval interface.

## User Flow

1. Run `src/repomind/main.py`.
2. Enter a repository directory path.
3. RepoMind resolves and validates the path.
4. It scans for supported source files.
5. It loads the files as LangChain documents.
6. It splits the documents into overlapping text chunks.
7. It creates normalized Hugging Face embeddings.
8. It persists the chunks and embeddings in a local Chroma vector store.
9. It reports success or prints a handled input/error message.

## Main Entry Point

`src/repomind/main.py`

- Prints the RepoMind banner.
- Accepts a repository path from standard input.
- Removes surrounding quotes and whitespace from the path.
- Calls `index_repository()`.
- Stops silently when indexing finds no supported files.
- Handles file, directory, OS, encoding, and value errors.

## Indexing Pipeline

`src/repomind/indexing/pipeline.py`

The pipeline is the main orchestration layer:

1. Resolves the repository path.
2. Calls `scan_repository()`.
3. Reports the number of discovered source files.
4. Calls `load_documents()`.
5. Calls `split_documents()` to create chunks.
6. Calls `create_vector_store()` with persistent storage at:
   `data/chroma_db/repo_mind`.
7. Returns the created Chroma vector store.

## Repository Scanning

`src/repomind/repository/scanner.py`

Supported extensions:

- JavaScript: `.js`, `.jsx`
- TypeScript: `.ts`, `.tsx`
- Python: `.py`

Ignored directories include:

- `.git`
- `.venv`
- `venv`
- `node_modules`
- `__pycache__`
- `dist`
- `build`

Ignored files include `.env`, `.env.local`, `.env.production`, and common package
lock files.

Behavior:

- Returns `relative` `Path` objects sorted lexicographically.
- Raises `FileNotFoundError` when the repository does not exist.
- Raises `NotADirectoryError` when the path is not a directory.

## Document Loading

`src/repomind/repository/document_loader.py`

- Uses LangChain `TextLoader` to read each UTF-8 text file.
- Verifies that every resolved file remains inside the repository root.
- Adds metadata:
  - `source`: repository-relative POSIX path
  - `file_name`: file basename
  - `extension`: lowercase file suffix

## Text Chunking

`src/repomind/indexing/text_splitter.py`

- Uses `RecursiveCharacterTextSplitter`.
- Maximum chunk size: 500 characters.
- Overlap: 50 characters.
- Split preference: blank lines, line breaks, spaces, then individual characters.
- Preserves document metadata on generated chunks.

## Embeddings

`src/repomind/indexing/embedding_model.py`

- Uses `sentence-transformers/all-MiniLM-L6-v2`.
- Runs on CPU.
- Normalizes embeddings.
- Supports both document embeddings and query embeddings.

## Vector Storage

`src/repomind/indexing/vector_store.py`

- Uses LangChain's Chroma integration.
- Collection name: `repomind_codebase`.
- Default persisted directory: `data/chroma_db`.
- Rejects an empty document list.
- Supports similarity search through the returned Chroma object.

## Tests

The test suite covers:

- Discovery of supported source files.
- Exclusion of ignored directories and secret/environment files.
- Loading documents with source metadata.
- Recursive splitting and 500-character chunk limits.
- The Hugging Face embedding setup.
- Chroma document creation and similarity search.

Test status: `3 passed` in the local virtual environment.

Some tests in `test_embeddings.py` and `test_vector_store.py` are executable
scripts rather than pytest test functions. Their print/similarity-search behavior
does not add pytest assertions.

## Packaging and Dependencies

- Package name: `repomind-lite`.
- Version: `0.1.0`.
- Python requirement: `>=3.10`.
- Setuptools is the build backend.
- Pytest and Ruff are development dependencies.

Important gap: `pyproject.toml` currently declares no runtime dependencies, even
though the implementation imports LangChain, Hugging Face embeddings, Sentence
Transformers-related packages, and Chroma. A clean environment cannot reliably
install the application from the declared manifest alone.

## Configuration

`.env.exmaple` contains placeholders for:

- `GROQ_API_KEY`
- `APP_ENV`

No runtime file in the implementation currently reads these values or contains
Groq/LLM integration code.

## Current Limitations

- No question answering or chat interface exists.
- The CLI only indexes repositories.
- No incremental index update or document reindexing logic exists.
- The existing Chroma collection is not merged or compared with previous indexes
  by repository identity.
- No CLI option is provided for chunk size, model selection, or storage location.
- Repository support is limited to JavaScript, TypeScript, and Python.
- Binary and special text files are not explicitly detected before loading.
- No README is present in the repository.
- Dependency declarations do not match actual runtime imports.
- `GROQ_API_KEY` is configured as an example but is not used.

## Suggested Next Implementation

Add a retrieval-and-generation layer that:

1. Accepts a user question.
2. Embeds the question with the existing model.
3. Performs similarity search over the persisted collection.
4. Sends relevant chunks and the question to an LLM.
5. Returns a grounded answer with source file references.
