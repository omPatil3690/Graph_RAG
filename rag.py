import json


def safe_json(value):

    if value is None:
        return "None"

    if isinstance(
        value,
        (list, dict)
    ):
        return json.dumps(
            value,
            indent=2
        )

    return str(value)


def serialize_actions(
    actions
):

    lines = []

    for action in actions:

        if not action:
            continue

        target = action.get(
            "target"
        )

        target_name = "Unknown"

        if target:

            target_name = (
                target.get(
                    "state_label"
                )
                or
                target.get(
                    "compound_name"
                )
                or
                target.get(
                    "id"
                )
            )

        lines.append(
            f"""
ACTION:
    Trigger:
        {action.get('trigger')}

    Type:
        {action.get('action')}

    Event:
        {action.get('event')}

    Narration:
        {action.get('narration')}

    Target:
        {target_name}
"""
        )

    return "\n".join(lines)


def serialize_state(
    node,
    actions
):

    permissions = (
        node.get(
            "permissions_required"
        )
        or []
    )

    elements = (
        node.get(
            "elements"
        )
        or []
    )

    forms = (
        node.get(
            "forms"
        )
        or []
    )

    filters = (
        node.get(
            "filters"
        )
        or []
    )

    tables = (
        node.get(
            "tables"
        )
        or []
    )

    return f"""
====================================================
STATE
====================================================

ID:
{node.get("id")}

STATE LABEL:
{node.get("state_label")}

COMPOUND NAME:
{node.get("compound_name")}

URL:
{node.get("url")}

PAGE TYPE:
{node.get("page_type")}

DESCRIPTION:
{node.get("description")}

FEATURE SUMMARY:
{node.get("feature_summary")}

AUTH REQUIRED:
{node.get("auth_required")}

PERMISSIONS:
{safe_json(permissions)}

----------------------------------------------------
ELEMENTS
----------------------------------------------------

{safe_json(elements)}

----------------------------------------------------
FORMS
----------------------------------------------------

{safe_json(forms)}

----------------------------------------------------
TABLES
----------------------------------------------------

{safe_json(tables)}

----------------------------------------------------
FILTERS
----------------------------------------------------

{safe_json(filters)}

----------------------------------------------------
AVAILABLE ACTIONS
----------------------------------------------------

{serialize_actions(actions)}

====================================================
"""


def serialize(
    records
):

    blocks = []

    seen = set()

    for record in records:

        node = record["node"]

        actions = (
            record["actions"]
        )

        node_id = (
            node.get("id")
        )

        if node_id in seen:
            continue

        seen.add(node_id)

        blocks.append(
            serialize_state(
                node,
                actions
            )
        )

    return "\n\n".join(
        blocks
    )