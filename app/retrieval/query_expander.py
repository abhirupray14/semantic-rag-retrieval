class MockGenerativeModel:
    """
    Mock implementation of
    Vertex AI GenerativeModel
    for query expansion.
    """

    def expand_query(
        self,
        query
    ):

        query = query.lower()

        expansions = {
               "sudden increases in user traffic":
                "high traffic scalability autoscaling "
                "load balancing concurrent requests "
                "rate limiting distributed infrastructure",

            "infrastructure failures":
                "fault tolerance redundancy replication "
                "disaster recovery failover "
                "system resilience high availability",

            "response time optimized":
                "latency reduction caching CDN "
                "performance optimization monitoring "
                "throughput high-volume requests",

            "asynchronous workloads":
                "message queues event-driven systems "
                "Kafka RabbitMQ workload distribution "
                "asynchronous communication",

            "semantic retrieval":
                "vector databases embeddings "
                "semantic similarity contextual retrieval "
                "nearest neighbor search query expansion"
        }

        expanded_query = query

        for keyword, expansion in expansions.items():

            if keyword in query:

                expanded_query += " " + expansion

        return expanded_query