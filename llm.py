from config import client

from retriever import retrieve

from rag import serialize


MODEL = "gpt-4o-mini"


def ask(question):

    records = retrieve(
        question
    )

    context = serialize(
        records
    )

    prompt = f"""
You are an expert system analyst.

You are answering questions
about a software application.

Use ONLY the graph context.

If information is not present,
say so.

If the user asks you to summarize the graph, make sure to cover all the details and all the paths in Breadth First Search Fashion. 

GRAPH CONTEXT:

{context}

QUESTION:

{question}
"""

    response = (
        client.chat.completions.create(
            model=MODEL,

            messages=[
                {
                    "role": "system",
                    "content":
                        "Answer using graph context."
                },
                {
                    "role": "user",
                    "content": prompt
                }
            ]
        )
    )

    answer = (
        response
        .choices[0]
        .message.content
    )

    print("\n")
    print("=" * 80)
    print("QUESTION")
    print("=" * 80)
    print(question)

    print("\n")
    print("=" * 80)
    print("ANSWER")
    print("=" * 80)
    print(answer)


if __name__ == "__main__":

    ask(
        "Which forms eventually redirect back to the dashboard?"
    )