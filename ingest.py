
import json

from config import driver


def neo4j_safe(value):

    if value is None:
        return None

    if isinstance(value, (dict, list)):
        return json.dumps(value)

    return value

def ingest_graph(tx, graph_meta):

    tx.run(
        """
        MERGE (g:Graph {id:$id})

        SET
            g.website_name = $website_name,
            g.website_url = $website_url,
            g.version = $version,
            g.crawl_mode = $crawl_mode,
            g.coverage_score = $coverage_score,
            g.verified = $verified
        """,
        id=graph_meta.get("id"),
        website_name=graph_meta.get("website_name"),
        website_url=graph_meta.get("website_url"),
        version=graph_meta.get("version"),
        crawl_mode=graph_meta.get("crawl_mode"),
        coverage_score=graph_meta.get("coverage_score"),
        verified=graph_meta.get("verified"),
    )


def ingest_state(tx, graph_id, node):

    human_name = (
        node.get("compound_name")
        or node.get("state_label")
        or node.get("title")
        or node.get("url")
        or node.get("id")
    )

    tx.run(
        """
        MERGE (s:State {id:$id})

        SET
            s.graph_id = $graph_id,

            s.name = $name,

            s.state_label = $state_label,
            s.compound_name = $compound_name,

            s.title = $title,

            s.url = $url,
            s.url_pattern = $url_pattern,

            s.page_type = $page_type,

            s.description = $description,
            s.feature_summary = $feature_summary,

            s.auth_required = $auth_required,

            s.permissions_required =
                $permissions_required,

            s.elements = $elements,
            s.forms = $forms,
            s.tables = $tables,
            s.filters = $filters,

            s.screenshot_path =
                $screenshot_path,

            s.verified = $verified,

            s.verification_confidence =
                $verification_confidence
        """,

        id=node.get("id"),

        graph_id=graph_id,

        name=human_name,

        state_label=node.get(
            "state_label"
        ),

        compound_name=node.get(
            "compound_name"
        ),

        title=node.get(
            "title"
        ),

        url=node.get(
            "url"
        ),

        url_pattern=node.get(
            "url_pattern"
        ),

        page_type=node.get(
            "page_type"
        ),

        description=node.get(
            "description"
        ),

        feature_summary=node.get(
            "feature_summary"
        ),

        auth_required=node.get(
            "auth_required"
        ),

        permissions_required=
            neo4j_safe(
                node.get(
                    "permissions_required",
                    []
                )
            ),

        elements=neo4j_safe(
            node.get(
                "elements",
                {}
            )
        ),

        forms=neo4j_safe(
            node.get(
                "forms",
                {}
            )
        ),

        tables=neo4j_safe(
            node.get(
                "tables",
                {}
            )
        ),

        filters=neo4j_safe(
            node.get(
                "filters",
                {}
            )
        ),

        screenshot_path=node.get(
            "screenshot_path"
        ),

        verified=node.get(
            "verified"
        ),

        verification_confidence=node.get(
            "verification_confidence"
        )
    )

    tx.run(
        """
        MATCH (g:Graph {
            id:$graph_id
        })

        MATCH (s:State {
            id:$state_id
        })

        MERGE (g)-[:CONTAINS]->(s)
        """,

        graph_id=graph_id,

        state_id=node.get("id")
    )


def ingest_transition(tx, edge):

    tx.run(
        """
        MATCH (src:State {
            id:$source
        })

        MATCH (dst:State {
            id:$target
        })

        MERGE (src)-[
            r:TRANSITION {
                id:$id
            }
        ]->(dst)

        SET
            r.action = $action,

            r.trigger_label =
                $trigger_label,

            r.event_name =
                $event_name,

            r.narration_hint =
                $narration_hint,

            r.requires_form_fill =
                $requires_form_fill,

            r.form_defaults =
                $form_defaults,

            r.guard =
                $guard,

            r.fallback_strategy =
                $fallback_strategy,

            r.verified =
                $verified,

            r.verification_confidence =
                $verification_confidence
        """,
        id=edge.get("id"),

        source=edge.get(
            "source_node_id"
        ),

        target=edge.get(
            "target_node_id"
        ),

        action=edge.get("action"),

        trigger_label=edge.get(
            "trigger_label"
        ),

        event_name=edge.get(
            "event_name"
        ),

        narration_hint=edge.get(
            "narration_hint"
        ),

        requires_form_fill=edge.get(
            "requires_form_fill",
            False
        ),

        form_defaults=neo4j_safe(
            edge.get(
                "form_defaults",
                {}
            )
        ),

        guard=edge.get(
            "guard"
        ),

        fallback_strategy=edge.get(
            "fallback_strategy"
        ),

        verified=edge.get(
            "verified"
        ),

        verification_confidence=edge.get(
            "verification_confidence"
        )
    )


def ingest(path):

    with open(
        path,
        "r",
        encoding="utf-8"
    ) as f:

        data = json.load(f)

    graph_meta = data["graph"]

    nodes = data["nodes"]

    edges = data["edges"]

    print(
        f"Graph: {graph_meta['website_name']}"
    )

    print(
        f"Nodes: {len(nodes)}"
    )

    print(
        f"Edges: {len(edges)}"
    )

    with driver.session() as session:

        session.execute_write(
            ingest_graph,
            graph_meta
        )

        for node in nodes:

            print(
                f"Creating State: "
                f"{node.get('id')}"
            )

            session.execute_write(
                ingest_state,
                graph_meta["id"],
                node
            )

        for edge in edges:

            print(
                f"Creating Edge: "
                f"{edge.get('id')}"
            )

            session.execute_write(
                ingest_transition,
                edge
            )

    print(
        "\nGraph ingestion complete."
    )


if __name__ == "__main__":

    ingest(
        "allnodes 1.json"
    )