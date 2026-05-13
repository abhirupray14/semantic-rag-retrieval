import json
import os


class Benchmark:

    def compare_retrieval_strategies(
        self,
        query,
        retriever,
        query_expander,
        top_k=3
    ):

        # ==============================
        # Strategy A
        # ==============================

        raw_results = retriever.retrieve(
            query=query,
            top_k=top_k
        )

        # ==============================
        # Query Expansion
        # ==============================

        expanded_query = (
            query_expander.expand_query(
                query
            )
        )

        # ==============================
        # Strategy B
        # ==============================

        enhanced_results = retriever.retrieve(
            query=expanded_query,
            top_k=top_k
        )

        benchmark_results = {

            "original_query": query,

            "expanded_query": expanded_query,

            "strategy_a_results": raw_results,

            "strategy_b_results": enhanced_results
        }

        return benchmark_results

    def save_results(
        self,
        results,
        output_path="outputs/benchmark_results.json"
    ):

        os.makedirs(
            os.path.dirname(output_path),
            exist_ok=True
        )

        with open(
            output_path,
            "w",
            encoding="utf-8"
        ) as file:

            json.dump(
                results,
                file,
                indent=4
            )