import os

from dotenv import load_dotenv

from neo4j import GraphDatabase
from openai import OpenAI

load_dotenv()

print("URI =", repr(os.getenv("NEO4J_URI")))
print("USER =", repr(os.getenv("NEO4J_USER")))

driver = GraphDatabase.driver(
    os.getenv("NEO4J_URI"),
    auth=(
        os.getenv("NEO4J_USER"),
        os.getenv("NEO4J_PASSWORD")
    )
)

client = OpenAI(
    api_key=os.getenv("OPENAI_API_KEY")
)