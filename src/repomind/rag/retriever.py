
from langchain_chroma import Chroma


def create_retriever(vector_store: Chroma):

    retriever = vector_store.as_retriever(
        search_type="similarity",
        search_kwargs={
            "k": 4
        },
    )

    return retriever
