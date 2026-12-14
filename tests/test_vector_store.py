
from repomind.indexing.vector_store import create_vector_store
from langchain_core.documents import Document


documents = [
    Document(
        page_content="The login function verifies user credentials.",
        metadata={"source": "auth.py"},
    ),
    Document(
        page_content="The database connection uses PostgreSQL.",
        metadata={"source": "database.py"},
    ),
    Document(
        page_content="The registration function creates a new user.",
        metadata={"source": "users.py"},
    ),
]

# Create and populate the vector database.
vector_store = create_vector_store(
    documents,
    persist_directory="data/test_chroma_db",
)

# Search for relevant documents.
results = vector_store.similarity_search(
    "Where is user authentication handled?",
    k=2,
)

print("\nRelevant documents:\n")

for result in results:
    print("Source:", result.metadata["source"])
    print("Content:", result.page_content)
    print("-----------------------------")
