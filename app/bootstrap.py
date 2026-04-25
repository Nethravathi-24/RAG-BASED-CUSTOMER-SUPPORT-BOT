from app.config import settings
from app.ingestion.chunker import chunk_docs
from app.ingestion.embedder import get_embeddings
from app.ingestion.loader import load_pdf
from app.retrieval.retriever import get_retriever
from app.vectorstore.chroma_store import (
    create_vector_store,
    load_vector_store,
)
from app.workflow.graph import build_graph


def initialize_graph():
    print("🔄 Initializing RAG system...")

    embedding = get_embeddings()

    if settings.CHROMA_PATH.exists():
        print("📦 Loading existing vector store...")
        vector_store = load_vector_store(embedding)

    else:
        print("📄 Loading PDF...")
        docs = load_pdf(str(settings.DATA_PDF_PATH))

        print("✂️ Chunking documents...")
        chunks = chunk_docs(docs)

        print("🧠 Creating vector store...")
        vector_store = create_vector_store(
            chunks,
            embedding,
        )

    print("🔍 Creating retriever...")
    retriever = get_retriever(vector_store)

    print("🧩 Building workflow graph...")
    graph = build_graph(retriever)

    print("✅ RAG system ready!")

    return graph


# ✅ THIS PART WAS MISSING
if __name__ == "__main__":
    graph = initialize_graph()

    print("\n💬 You can now test queries.\n")

    while True:
        query = input("Ask a question (or type 'exit'): ")

        if query.lower() == "exit":
            print("👋 Exiting...")
            break

        result = graph.invoke(
            {
                "query": query,
                "context": [],
                "response": "",
                "confidence": 0.0,
                "escalate": False,
                "ticket_id": "",
            }
        )

        print("\n🤖 Response:")
        print(result["response"])
        print(f"📊 Confidence: {result['confidence']}")
        print("-" * 50)