from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_community.vectorstores import Chroma

CHROMA_DIR = "chroma_db"


def answer_from_docs(question, docs):
    if not docs:
        return "I could not find that information in the provided documents."

    answer_lines = []
    answer_lines.append(f"Question: {question}\n")
    answer_lines.append("Top matching lease sections:\n")

    for i, doc in enumerate(docs, start=1):
        source_name = doc.metadata.get("source", "Unknown source")
        page_num = doc.metadata.get("page", "N/A")
        snippet = doc.page_content[:400].strip().replace("\n", " ")

        answer_lines.append(f"Result {i}")
        answer_lines.append(f"Source: {source_name}, page {page_num}")
        answer_lines.append(f"Text: {snippet}")
        answer_lines.append("")

    return "\n".join(answer_lines)


def main():
    print("Starting Apartment Lease / Housing FAQ Bot...")

    embeddings = HuggingFaceEmbeddings(model_name="all-MiniLM-L6-v2")
    vector_store = Chroma(
        persist_directory=CHROMA_DIR,
        embedding_function=embeddings
    )

    retriever = vector_store.as_retriever(search_kwargs={"k": 3})

    print("Type your question below. Type 'exit' to quit.\n")

    while True:
        user_question = input("Ask a question: ").strip()

        if user_question.lower() == "exit":
            print("Goodbye.")
            break

        retrieved_docs = retriever.invoke(user_question)
        answer = answer_from_docs(user_question, retrieved_docs)

        print("\nAnswer:")
        print(answer)
        print("-" * 60)


if __name__ == "__main__":
    main()