from config import driver


def find_path(
    source_id,
    target_id
):

    with driver.session() as session:

        result = session.run(
            """
            MATCH p = shortestPath(

                (a:State {
                    id:$source
                })

                -

                [:TRANSITION*]

                ->

                (b:State {
                    id:$target
                })
            )

            RETURN p
            """,

            source=source_id,
            target=target_id
        )

        record = result.single()

        if not record:

            print(
                "No path found"
            )

            return

        path = record["p"]

        print("\n")
        print("=" * 60)
        print("PATH")
        print("=" * 60)

        for node in path.nodes:

            print(
                node.get(
                    "state_label"
                )
                or
                node.get(
                    "id"
                )
            )


if __name__ == "__main__":

    find_path(
        "leave_home",
        "new_leave"
    )