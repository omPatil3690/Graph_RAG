import json

from config import (
    driver,
    client
)

EMBEDDING_MODEL = (
    "text-embedding-3-small"
)


def parse_json_field(value):

    if value is None:
        return {}

    if isinstance(value, str):

        try:
            return json.loads(value)

        except:
            return {}

    return value


def extract_texts(obj):

    texts = []

    if isinstance(obj, dict):

        for value in obj.values():

            texts.extend(
                extract_texts(value)
            )

    elif isinstance(obj, list):

        for item in obj:

            texts.extend(
                extract_texts(item)
            )

    elif isinstance(obj, str):

        texts.append(obj)

    return texts


def build_state_summary(state):

    elements = parse_json_field(
        state["elements"]
    )

    forms = parse_json_field(
        state["forms"]
    )

    tables = parse_json_field(
        state["tables"]
    )

    filters = parse_json_field(
        state["filters"]
    )

    permissions = parse_json_field(
        state["permissions_required"]
    )

    element_text = ", ".join(
        extract_texts(elements)
    )

    form_text = ", ".join(
        extract_texts(forms)
    )

    table_text = ", ".join(
        extract_texts(tables)
    )

    filter_text = ", ".join(
        extract_texts(filters)
    )

    permission_text = ", ".join(
        permissions
        if isinstance(
            permissions,
            list
        )
        else []
    )

    return f"""
STATE:
{state.get('state_label')}

PAGE TYPE:
{state.get('page_type')}

DESCRIPTION:
{state.get('description')}

FEATURE SUMMARY:
{state.get('feature_summary')}

PERMISSIONS:
{permission_text}

ELEMENTS:
{element_text}

FORMS:
{form_text}

TABLES:
{table_text}

FILTERS:
{filter_text}
"""


def create_embedding(text):

    response = (
        client.embeddings.create(
            model=EMBEDDING_MODEL,
            input=text
        )
    )

    return (
        response
        .data[0]
        .embedding
    )


def embed_states():

    with driver.session() as session:

        result = session.run(
            """
            MATCH (s:State)

            RETURN
                s.id as id,
                s.state_label as state_label,
                s.page_type as page_type,
                s.description as description,
                s.feature_summary as feature_summary,

                s.permissions_required
                    as permissions_required,

                s.elements as elements,
                s.forms as forms,
                s.tables as tables,
                s.filters as filters
            """
        )

        states = list(result)

        print(
            f"Found {len(states)} states"
        )

        for state in states:

            summary = (
                build_state_summary(
                    state
                )
            )

            embedding = (
                create_embedding(
                    summary
                )
            )

            session.run(
                """
                MATCH (s:State {
                    id:$id
                })

                SET
                    s.summary=$summary,

                    s.embedding=$embedding
                """,
                id=state["id"],
                summary=summary,
                embedding=embedding
            )

            print(
                f"Embedded: "
                f"{state['id']}"
            )

    print(
        "\nEmbedding complete."
    )


def embed_workflows():

    with driver.session() as session:

        result = session.run(
            """
            MATCH (w:WorkflowSummary)
            RETURN w.id as id, w.summary as summary
            """
        )
        
        workflows = list(result)
        print(f"Found {len(workflows)} workflows to embed")

        for w in workflows:
            if not w["summary"]:
                continue
                
            embedding = create_embedding(w["summary"])

            session.run(
                """
                MATCH (w:WorkflowSummary {id:$id})
                SET w.embedding = $embedding
                """,
                id=w["id"],
                embedding=embedding
            )
            print(f"Embedded Workflow: {w['id']}")


def embed_graph_summaries():

    with driver.session() as session:

        result = session.run(
            """
            MATCH (g:GraphSummary)
            RETURN g.id as id, g.summary as summary
            """
        )
        
        summaries = list(result)
        print(f"Found {len(summaries)} graph summaries to embed")

        for g in summaries:
            if not g["summary"]:
                continue
                
            embedding = create_embedding(g["summary"])

            session.run(
                """
                MATCH (g:GraphSummary {id:$id})
                SET g.embedding = $embedding
                """,
                id=g["id"],
                embedding=embedding
            )
            print(f"Embedded Graph Summary: {g['id']}")


if __name__ == "__main__":

    embed_states()
    embed_workflows()
    embed_graph_summaries()