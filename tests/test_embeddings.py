
from repomind.indexing.embedding_model import get_embedding_model


embedding_model = get_embedding_model()

texts = [
    "User authentication verifies login credentials.",
    "The application connects to a database.",
    "Password verification checks user identity.",
]

# Convert text into vectors.
vectors = embedding_model.embed_documents(texts)

# Convert a user question into a vector.
query_vector = embedding_model.embed_query(
    "Where is user login authentication handled?"
)

print("Number of document vectors:", len(vectors))
print("Document vector dimensions:", len(vectors[0]))
print("Query vector dimensions:", len(query_vector))

print("\nFirst vector preview:")
print(vectors[0][:10])
