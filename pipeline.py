import argparse
import time

from create_indices import create_indexes
from ingest import ingest
from graph_summarizer import summarize_states, summarize_workflows, summarize_graph, print_graph_summary
from embed import embed_states, embed_workflows, embed_graph_summaries

def run_pipeline(data_path):
    start_time = time.time()
    
    print("\n=============================================")
    print("🚀 STARTING GRAPH RAG PIPELINE")
    print("=============================================\n")
    
    print("=== Step 1: Creating Indices ===")
    create_indexes()
    
    print("\n=== Step 2: Ingesting Data ===")
    ingest(data_path)
    
    print("\n=== Step 3: Summarizing Graph ===")
    summarize_states()
    summarize_workflows()
    summarize_graph()
    
    print("\n=== Step 4: Generating Embeddings ===")
    embed_states()
    embed_workflows()
    embed_graph_summaries()
    
    print("\n=============================================")
    print(f"✅ PIPELINE COMPLETE in {time.time() - start_time:.2f} seconds")
    print("=============================================\n")
    
    print_graph_summary()

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Run the Graph RAG Data Pipeline")
    parser.add_argument(
        "--data", 
        type=str, 
        default="allnodes 1.json", 
        help="Path to the JSON graph data to ingest"
    )
    args = parser.parse_args()
    
    run_pipeline(args.data)
