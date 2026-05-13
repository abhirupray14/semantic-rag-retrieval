from app.ingestion.loader import DocumentLoader
from app.ingestion.chunker import SlidingWindowChunker

from app.embeddings.mock_vertex_embedding import (
    MockTextEmbeddingModel
)

from app.vectorstore.faiss_store import (
    FAISSVectorStore
)

from app.retrieval.retriever import Retriever

from app.retrieval.query_expander import (
    MockGenerativeModel
)

from app.retrieval.benchmark import Benchmark


def main():


    ##### 1. INGESTION
    

    loader = DocumentLoader()

    raw_text = loader.load_text(
        "app/data/system_design.txt"
    )

    
    #### 2. CHUNKING
    

    chunker = SlidingWindowChunker(
        chunk_size=80,
        overlap=15
    )

    chunks = chunker.chunk_text(
        raw_text
    )

    print(f"\nTotal Chunks Created: {len(chunks)}")

    
    ### 3. EMBEDDING GENERATION
    

    embedding_model = MockTextEmbeddingModel()

    embeddings = embedding_model.get_embeddings(
        chunks
    )

    embedding_dimension = (
        embedding_model.get_embedding_dimension()
    )

    print(
        f"\nEmbedding Dimension: "
        f"{embedding_dimension}"
    )

    
    ### 4. VECTOR STORE
   

    vector_store = FAISSVectorStore(
        embedding_dimension=embedding_dimension,
        metric="cosine"
    )

    vector_store.add_embeddings(
        embeddings=embeddings,
        documents=chunks
    )

    print("\nEmbeddings stored in FAISS index.")

    
    #### 5. RETRIEVER


    retriever = Retriever(
        embedding_model=embedding_model,
        vector_store=vector_store
    )

    ###### 6. QUERY EXPANSION MODEL


    query_expander = MockGenerativeModel()

    
    ###### 7. BENCHMARKING

    benchmark = Benchmark()

    queries = [

        "How does the platform manage sudden increases in user traffic?",

        "How does the architecture recover from infrastructure failures?",

        "How is application response time optimized in distributed systems?"
    ]

    all_results = []

    for query in queries:

        print("\n" + "=" * 80)

        benchmark_results = (
            benchmark.compare_retrieval_strategies(
                query=query,
                retriever=retriever,
                query_expander=query_expander,
                top_k=3
            )
        )

        all_results.append(
            benchmark_results
        )

        #### Query Information

        print(f"\nOriginal Query:\n{query}")

        print(
            f"\nExpanded Query:\n"
            f"{benchmark_results['expanded_query']}"
        )

        #### Strategy A Results

        print("\nStrategy A: Raw Vector Search")

        for idx, result in enumerate(
            benchmark_results[
                "strategy_a_results"
            ],
            start=1
        ):

            print(f"\nResult {idx}")

            print(
                f"Score: "
                f"{result['score']:.4f}"
            )

            print(
                f"Document:\n"
                f"{result['document']}"
            )

        #### Strategy B Results
        

        print(
            "\nStrategy B: "
            "AI-Enhanced Retrieval"
        )

        for idx, result in enumerate(
            benchmark_results[
                "strategy_b_results"
            ],
            start=1
        ):

            print(f"\nResult {idx}")

            print(
                f"Score: "
                f"{result['score']:.4f}"
            )

            print(
                f"Document:\n"
                f"{result['document']}"
            )

    
    ####### 8. SAVE BENCHMARK RESULTS
    

    benchmark.save_results(
        all_results
    )

    print(
        "\nBenchmark results saved to:\n"
        "outputs/benchmark_results.json"
    )


if __name__ == "__main__":

    main()