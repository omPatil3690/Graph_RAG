from config import driver


QUERIES = [

    # --------------------------------------------------
    # State ID uniqueness
    # --------------------------------------------------

    """
    CREATE CONSTRAINT state_id_unique
    IF NOT EXISTS

    FOR (s:State)

    REQUIRE s.id IS UNIQUE
    """,

    # --------------------------------------------------
    # Graph ID uniqueness
    # --------------------------------------------------

    """
    CREATE CONSTRAINT graph_id_unique
    IF NOT EXISTS

    FOR (g:Graph)

    REQUIRE g.id IS UNIQUE
    """,

    # --------------------------------------------------
    # Vector index
    # --------------------------------------------------

    """
    CREATE VECTOR INDEX state_embeddings
    IF NOT EXISTS

    FOR (s:State)

    ON s.embedding

    OPTIONS {
        indexConfig: {

            `vector.dimensions`: 1536,

            `vector.similarity_function`:
                'cosine'
        }
    }
    """,

    # --------------------------------------------------
    # URL lookup
    # --------------------------------------------------

    """
    CREATE INDEX state_url_index
    IF NOT EXISTS

    FOR (s:State)

    ON (s.url)
    """,

    # --------------------------------------------------
    # Page type lookup
    # --------------------------------------------------

    """
    CREATE INDEX state_page_type_index
    IF NOT EXISTS

    FOR (s:State)

    ON (s.page_type)
    """
]


def create_indexes():

    with driver.session() as session:

        for query in QUERIES:

            try:

                session.run(query)

                print(
                    "Created:"
                )

                print(query[:100])

            except Exception as e:

                print(
                    "Failed:"
                )

                print(e)

    print(
        "\nAll indexes processed."
    )


if __name__ == "__main__":

    create_indexes()