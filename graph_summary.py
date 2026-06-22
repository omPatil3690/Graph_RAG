from config import driver


def summary():

    with driver.session() as session:

        state_count = session.run(
            """
            MATCH (s:State)

            RETURN count(s) AS c
            """
        ).single()["c"]

        edge_count = session.run(
            """
            MATCH ()-[r:TRANSITION]->()

            RETURN count(r) AS c
            """
        ).single()["c"]

        page_types = session.run(
            """
            MATCH (s:State)

            RETURN
            collect(
                DISTINCT s.page_type
            ) AS types
            """
        ).single()["types"]

        print("\n")
        print("=" * 60)
        print("GRAPH SUMMARY")
        print("=" * 60)

        print(
            f"States: {state_count}"
        )

        print(
            f"Transitions: {edge_count}"
        )

        print(
            f"Page Types: {page_types}"
        )


if __name__ == "__main__":

    summary()