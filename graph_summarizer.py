from config import driver, client

MODEL = "gpt-4.1-mini"


# ==========================================
# LLM HELPER
# ==========================================

def llm(prompt: str) -> str:

    response = client.chat.completions.create(
        model=MODEL,
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    return response.choices[0].message.content


# ==========================================
# STATE SUMMARIES
# ==========================================

def summarize_states():

    print("\nGenerating state summaries...")

    with driver.session() as session:

        result = session.run("""
        MATCH (s:State)

        OPTIONAL MATCH
            (s)-[r:TRANSITION]->(n)

        RETURN
            s,
            collect({
                action:r.action,
                trigger:r.trigger,
                target:n.title
            }) as transitions
        """)

        for row in result:

            state = row["s"]
            transitions = row["transitions"]

            actions = []

            for t in transitions:

                if t["trigger"]:

                    actions.append(
                        f"- {t['trigger']} -> {t['target']}"
                    )

            prompt = f"""
You are analyzing a web application state.

State Name:
{state.get('title','')}

Description:
{state.get('description','')}

Feature Summary:
{state.get('feature_summary','')}

Available Actions:
{chr(10).join(actions)}

Create:

1. Purpose
2. Key Actions
3. What users can accomplish

Keep under 150 words.
"""

            summary = llm(prompt)

            session.run(
                """
                MATCH (s:State {id:$id})

                SET
                    s.summary=$summary
                """,
                id=state["id"],
                summary=summary
            )

            print(
                f"State summarized: {state['title']}"
            )


# ==========================================
# EXTRACT WORKFLOWS
# ==========================================

def extract_workflows():

    print("\nExtracting workflows...")

    workflows = []

    with driver.session() as session:

        result = session.run("""
        MATCH p=
            (:State)-[
                :TRANSITION*1..4
            ]->(:State)

        RETURN p

        LIMIT 500
        """)

        for row in result:

            path = row["p"]

            states = []

            relationships = list(
                path.relationships
            )

            nodes = list(
                path.nodes
            )

            if len(nodes) < 2:
                continue

            workflow_text = []

            for i in range(
                len(relationships)
            ):

                start = nodes[i]

                rel = relationships[i]

                end = nodes[i + 1]

                trigger = rel.get(
                    "trigger",
                    "action"
                )

                workflow_text.append(
                    f"{start.get('title','Unknown')} "
                    f"--{trigger}--> "
                    f"{end.get('title','Unknown')}"
                )

            workflows.append(
                "\n".join(
                    workflow_text
                )
            )

    return workflows


# ==========================================
# WORKFLOW SUMMARIES
# ==========================================

def summarize_workflows():

    workflows = extract_workflows()

    print(
        f"\nFound {len(workflows)} workflows"
    )

    with driver.session() as session:

        for idx, workflow in enumerate(
            workflows
        ):

            prompt = f"""
Analyze this application workflow.

Workflow:

{workflow}

Return:

Workflow Name:
Purpose:
User Goal:

Keep concise.
"""

            summary = llm(prompt)

            session.run(
                """
                MERGE (
                    w:WorkflowSummary {
                        id:$id
                    }
                )

                SET
                    w.workflow=$workflow,
                    w.summary=$summary
                """,
                id=f"workflow_{idx}",
                workflow=workflow,
                summary=summary
            )

            print(
                f"Workflow summarized: {idx}"
            )


# ==========================================
# GRAPH SUMMARY
# ==========================================

def summarize_graph():

    print(
        "\nGenerating graph summary..."
    )

    with driver.session() as session:

        states = session.run("""
        MATCH (s:State)

        RETURN
            s.title as title,
            s.summary as summary
        """)

        state_text = []

        for row in states:

            state_text.append(
                f"""
STATE:
{row['title']}

{row['summary']}
"""
            )

        workflows = session.run("""
        MATCH
            (w:WorkflowSummary)

        RETURN
            w.summary as summary
        """)

        workflow_text = []

        for row in workflows:

            workflow_text.append(
                row["summary"]
            )

    prompt = f"""
You are analyzing an entire web application.

STATE SUMMARIES

{chr(10).join(state_text)}

WORKFLOW SUMMARIES

{chr(10).join(workflow_text)}

Generate:

1. Application Overview
2. Major Capabilities
3. Key User Journeys
4. Important Forms
5. Navigation Structure

Maximum 800 words.
"""

    graph_summary = llm(prompt)

    with driver.session() as session:

        session.run("""
        MERGE (
            g:GraphSummary {
                id:'main'
            }
        )

        SET
            g.summary=$summary
        """,
        summary=graph_summary)

    print(
        "\nGraph summary stored."
    )


# ==========================================
# PRINT GRAPH SUMMARY
# ==========================================

def print_graph_summary():

    with driver.session() as session:

        result = session.run("""
        MATCH
            (g:GraphSummary)

        RETURN g.summary as summary
        """)

        row = result.single()

        if row:

            print(
                "\n================================="
            )

            print(
                "GRAPH SUMMARY"
            )

            print(
                "=================================\n"
            )

            print(
                row["summary"]
            )


# ==========================================
# MAIN
# ==========================================

if __name__ == "__main__":

    summarize_states()

    summarize_workflows()

    summarize_graph()

    print_graph_summary()