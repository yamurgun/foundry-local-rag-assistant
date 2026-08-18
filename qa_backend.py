import json
import sys

from foundry_local_sdk import Configuration, FoundryLocalManager

from database import load_chunks
from rag_cli import build_context
from retrieval import find_general_chunks


EMBEDDING_MODEL_NAME = "qwen3-embedding-0.6b"
CHAT_MODEL_NAME = "phi-3.5-mini"


def retrieve_results(manager, query):
    chunks = load_chunks()

    embedding_model = manager.catalog.get_model(
        EMBEDDING_MODEL_NAME
    )

    embedding_model.download()
    embedding_model.load()

    try:
        client = embedding_model.get_embedding_client()
        response = client.generate_embedding(query)
        query_embedding = response.data[0].embedding

        return find_general_chunks(
            query_embedding,
            chunks,
            top_k=6,
        )

    finally:
        embedding_model.unload()


def generate_answer(manager, query, results):
    context = build_context(results)

    chat_model = manager.catalog.get_model(
        CHAT_MODEL_NAME
    )

    chat_model.download()
    chat_model.load()

    messages = [
        {
            "role": "system",
            "content": (
                "You are CareerLens, a careful career assistant. "
                "Use only the supplied document context. "
                "Do not invent experience, requirements, salaries, "
                "or company information. Treat each source file as "
                "independent. If the answer is unsupported, say that "
                "the information was not found. Answer in the same "
                "language as the question. Keep the answer concise.\n\n"
                f"DOCUMENT CONTEXT:\n{context}"
            ),
        },
        {
            "role": "user",
            "content": query,
        },
    ]

    answer_parts = []

    try:
        client = chat_model.get_chat_client()

        for chunk in client.complete_streaming_chat(messages):
            if not chunk.choices:
                continue

            content = chunk.choices[0].delta.content

            if content:
                answer_parts.append(content)

        return "".join(answer_parts).strip()

    finally:
        chat_model.unload()


def main():
    if len(sys.argv) < 2:
        raise ValueError("A question must be supplied.")

    query = sys.argv[1].strip()

    if not query:
        raise ValueError("The question cannot be empty.")

    config = Configuration(
        app_name="careerlens_qa_backend"
    )

    FoundryLocalManager.initialize(config)
    manager = FoundryLocalManager.instance

    results = retrieve_results(manager, query)

    if not results or results[0]["score"] < 0.22:
        payload = {
            "answer": (
                "The answer could not be supported "
                "by the available documents."
            ),
            "sources": [],
            "evidence": [],
        }
    else:
        answer = generate_answer(
            manager,
            query,
            results,
        )

        payload = {
            "answer": answer,
            "sources": sorted(
                {
                    result["chunk"]["source"]
                    for result in results
                }
            ),
            "evidence": [
                {
                    "source": result["chunk"]["source"],
                    "score": round(result["score"], 4),
                    "content": result["chunk"]["content"],
                }
                for result in results
            ],
        }

    print(
        "__CAREERLENS_RESULT__"
        + json.dumps(
            payload,
            ensure_ascii=False,
        )
    )


if __name__ == "__main__":
    main()