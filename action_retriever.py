from config import driver


def actions_for_state(
    state_id
):

    with driver.session() as session:

        result = session.run(
            """
            MATCH

            (s:State {
                id:$state_id
            })

            -

            [r:TRANSITION]

            ->

            (target)

            RETURN

                r.action
                    AS action,

                r.trigger_label
                    AS trigger,

                r.event_name
                    AS event,

                r.narration_hint
                    AS narration,

                target.state_label
                    AS target
            """,

            state_id=state_id
        )

        actions = list(result)

        print("\n")
        print("=" * 60)
        print(
            f"ACTIONS FOR {state_id}"
        )
        print("=" * 60)

        for action in actions:

            print()

            print(
                f"Trigger: "
                f"{action['trigger']}"
            )

            print(
                f"Action: "
                f"{action['action']}"
            )

            print(
                f"Event: "
                f"{action['event']}"
            )

            print(
                f"Target: "
                f"{action['target']}"
            )


if __name__ == "__main__":

    actions_for_state(
        "leave_home"
    )