
from repomind.indexing.pipeline import index_repository
from repomind.rag.retriever import create_retriever


def main():

    print("================================")
    print("       Welcome to RepoMind")
    print("================================")

    repository_path = input(
        "\nEnter the repository path: "
    ).strip().strip('"')

    try:

        # Step 1: Index the repository.
        vector_store = index_repository(repository_path)

        if vector_store is None:
            return

        # Step 2: Create the retriever.
        retriever = create_retriever(vector_store)

        print("\nRepository is ready for questions!")

        # Step 3: Ask questions.
        while True:

            question = input(
                "\nAsk RepoMind (type 'exit' to quit): "
            ).strip()

            if question.lower() == "exit":
                break

            if not question:
                continue

            # Step 4: Retrieve relevant documents.
            results = retriever.invoke(question)

            print("\nRelevant code chunks:")

            if not results:
                print("No relevant documents found.")
                continue

            for index, document in enumerate(results, start=1):

                print(f"\n--- Result {index} ---")
                print(f"Source: {document.metadata['source']}")
                print(document.page_content)

    except (
        FileNotFoundError,
        NotADirectoryError,
        OSError,
        UnicodeDecodeError,
        ValueError,
    ) as error:

        print(f"\nError: {error}")


if __name__ == "__main__":
    main()
