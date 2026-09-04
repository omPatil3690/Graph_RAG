# Graph RAG for Web UI Navigation

This repository implements a **Graph Retrieval-Augmented Generation (Graph RAG)** system, leveraging **Neo4j** as a graph database and **OpenAI's LLMs** for generating embeddings and summarizations. The primary domain of this project is analyzing web application UI states, navigational pathways, and user actions.

By modeling a web application as a state machine graph (where nodes represent UI states/pages and edges represent transitions/actions), the system enables advanced querying, summarization, and retrieval of web UI structures. This is particularly useful for AI agents, web scrapers, and UI testing bots that need to understand application workflows autonomously.

## 🛠️ Tech Stack

- **Graph Database**: [Neo4j](https://neo4j.com/) (Used for storing UI states, transitions, vector embeddings, and running shortest-path algorithms)
- **Embeddings & LLMs**: [OpenAI API](https://openai.com/) (`text-embedding-3-small` for vector search, `gpt-4.1-mini` for graph/workflow summarization)
- **Language**: Python 3.x
- **Libraries**: 
  - `neo4j` (Official Python driver)
  - `openai` (Official OpenAI Python client)
  - `python-dotenv` (Environment variable management)

## 🗂️ Project Structure & Core Components

- **`pipeline.py`**: The main orchestrator script that runs the entire setup flow (indices -> ingestion -> summarization -> embedding) in the correct logical sequence.
- **`config.py`**: Manages secure connections to the Neo4j instance and OpenAI API using environment variables.
- **`ingest.py`**: Parses UI state definitions from JSON files (e.g., `allnodes 1.json`) and populates the Neo4j graph using Cypher `MERGE` statements.
- **`create_indices.py`**: Sets up constraints and indices in Neo4j, including vector indices required for similarity search over OpenAI embeddings.
- **`embed.py`**: Extracts information from UI states, workflows, and global graphs, formats them, and uses OpenAI's embedding model to store vector representations.
- **`retriever.py`**: Queries the Neo4j vector index to find relevant UI states based on a query text and returns matching nodes alongside their available actions.
- **`action_retriever.py`**: Retrieves all available outward actions/transitions for a given UI state ID.
- **`rag.py`**: Formats and serializes state data into human-readable text blocks, designed to be fed as context into an LLM.
- **`path_finder.py`**: Finds the shortest logical path between two UI states using Neo4j's built-in `shortestPath` function.
- **`graph_summarizer.py`**: Uses an LLM to generate concise human-readable summaries for individual UI states, multi-step workflows, and a comprehensive summary of the entire application.

## ⚙️ Prerequisites & Setup

1. **Neo4j Database**: A running instance of Neo4j with vector index support.
2. **OpenAI API Key**: For text embeddings and LLM completions.
3. **Configure Environment:** Create a `.env` file in the root directory with the following variables (see `.env.example`):
   ```env
   NEO4J_URI=bolt://localhost:7687
   NEO4J_USER=neo4j
   NEO4J_PASSWORD=your_password
   OPENAI_API_KEY=sk-...
   ```
4. **Install Dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

## 🚀 Usage

### 1. Data Ingestion Pipeline
Instead of running multiple initial scripts separately, the repository provides a streamlined `pipeline.py` that orchestrates the entire ingestion and enrichment process in the correct functional order:
1. **Creates indices** (Graph constraints and vector indices for States, Workflows, and Graph summaries)
2. **Ingests data** (Loads raw JSON graphs into Neo4j)
3. **Summarizes** (Generates hierarchical structural summaries using LLMs)
4. **Embeds** (Creates semantic vector embeddings for structural components)

```bash
# Run the complete setup pipeline on default data (allnodes 1.json)
python pipeline.py

# Or specify a custom JSON file
python pipeline.py --data "sample_graph.json"
```

### 2. Querying & Retrieval
You can retrieve relevant UI states by querying the vector index. Under the hood, this embeds your query and performs a similarity search against the state nodes.
```bash
python retriever.py
```

### 3. Fetching Actions for a State
To see what actions can be taken from a specific UI state, use the action retriever (default example looks up actions for the `leave_home` state):
```bash
python action_retriever.py
```

### 4. Pathfinding
Find the shortest series of UI interactions to navigate from a source state to a target state (useful for structural graph traversal):
```bash
python path_finder.py
```
