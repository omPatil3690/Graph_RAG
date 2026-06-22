# Graph Report - .  (2026-06-18)

## Corpus Check
- cluster-only mode — file stats not available

## Summary
- 39 nodes · 57 edges · 5 communities
- Extraction: 100% EXTRACTED · 0% INFERRED · 0% AMBIGUOUS
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `a850810b`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- [[_COMMUNITY_Community 1|Community 1]]
- [[_COMMUNITY_Community 2|Community 2]]
- [[_COMMUNITY_Community 3|Community 3]]
- [[_COMMUNITY_Community 4|Community 4]]

## God Nodes (most connected - your core abstractions)
1. `build_state_summary()` - 4 edges
2. `llm()` - 4 edges
3. `serialize_state()` - 4 edges
4. `serialize()` - 4 edges
5. `retrieve()` - 4 edges
6. `embed_states()` - 3 edges
7. `summarize_workflows()` - 3 edges
8. `neo4j_safe()` - 3 edges
9. `ask()` - 3 edges
10. `parse_json_field()` - 2 edges

## Surprising Connections (you probably didn't know these)
- `ask()` --calls--> `serialize()`  [EXTRACTED]
  llm.py → rag.py
- `ask()` --calls--> `retrieve()`  [EXTRACTED]
  llm.py → retriever.py

## Import Cycles
- None detected.

## Communities (5 total, 0 thin omitted)

### Community 1 - "Community 1"
Cohesion: 0.38
Nodes (7): ask(), safe_json(), serialize(), serialize_actions(), serialize_state(), create_query_embedding(), retrieve()

### Community 2 - "Community 2"
Cohesion: 0.48
Nodes (5): extract_workflows(), llm(), summarize_graph(), summarize_states(), summarize_workflows()

### Community 3 - "Community 3"
Cohesion: 0.60
Nodes (5): build_state_summary(), create_embedding(), embed_states(), extract_texts(), parse_json_field()

### Community 4 - "Community 4"
Cohesion: 0.47
Nodes (3): ingest_state(), ingest_transition(), neo4j_safe()

## Suggested Questions
_Not enough signal to generate questions. This usually means the corpus has no AMBIGUOUS edges, no bridge nodes, no INFERRED relationships, and all communities are tightly cohesive. Add more files or run with --mode deep to extract richer edges._