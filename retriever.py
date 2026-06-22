from config import (
    driver,
    client
)


EMBEDDING_MODEL = (
    "text-embedding-3-small"
)

TOP_K = 5


def create_query_embedding(
    query
):

    response = (
        client.embeddings.create(
            model=EMBEDDING_MODEL,
            input=query
        )
    )

    return (
        response
        .data[0]
        .embedding
    )


def retrieve(
    query
):

    embedding = (
        create_query_embedding(
            query
        )
    )

    with driver.session() as session:

        result = session.run(
            """
            CALL db.index.vector.queryNodes(
                'state_embeddings',
                $top_k,
                $embedding
            )

            YIELD node, score

            OPTIONAL MATCH
                (node)-[
                    r:TRANSITION
                ]->(neighbor)

            RETURN

                node,

                score,

                collect(
                    DISTINCT {

                        action:
                            r.action,

                        trigger:
                            r.trigger_label,

                        narration:
                            r.narration_hint,

                        event:
                            r.event_name,

                        target:
                            neighbor
                    }

                ) AS actions

            ORDER BY score DESC
            """,
            embedding=embedding,
            top_k=TOP_K
        )

        return list(result)