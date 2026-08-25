import json
import sys

from foundry_local_sdk import Configuration, FoundryLocalManager

from database import load_chunks
from rag_cli import build_context
from retrieval import find_general_chunks


EMBEDDING_MODEL_NAME = "qwen3-embedding-0.6b"
CHAT_MODEL_NAME = "phi-3.5-mini"


def choose_relevant_sources(query):
    query_lower = query.lower()

    sources = {"candidate_profile.txt"}
    specific_topic_found = False

    profile_phrases = [
        "professional background",
        "candidate profile",
        "maya's background",
        "maya’s background",
        "maya's experience",
        "maya’s experience",
        "summarize maya",
        "tell me about maya",
    ]

    if any(
        phrase in query_lower
        for phrase in profile_phrases
    ):
        specific_topic_found = True

    if "customer insights" in query_lower:
        sources.add("customer_insights_role.txt")
        specific_topic_found = True

    elif (
        "business intelligence" in query_lower
        or "bi analyst" in query_lower
    ):
        sources.add("bi_analyst_role.txt")
        specific_topic_found = True

    elif (
        "junior data analyst" in query_lower
        or "data analyst" in query_lower
    ):
        sources.add("data_analyst_role.txt")
        specific_topic_found = True

    if "interview" in query_lower:
        sources.add("interview_guide.txt")
        specific_topic_found = True

    if any(
        phrase in query_lower
        for phrase in [
            "roadmap",
            "skill gap",
            "skills gap",
            "development plan",
            "learning plan",
        ]
    ):
        sources.add("skills_roadmap.txt")
        specific_topic_found = True

    if specific_topic_found:
        return sources

    return None

def retrieve_results(manager, query):
    chunks = load_chunks()

    relevant_sources = choose_relevant_sources(query)

    if relevant_sources:
        chunks = [
            chunk
            for chunk in chunks
            if chunk["source"] in relevant_sources
        ]

    query_lower = query.lower()
    search_query = query

    profile_phrases = [
        "professional background",
        "candidate profile",
        "maya's background",
        "maya’s background",
        "maya's experience",
        "maya’s experience",
        "summarize maya",
        "tell me about maya",
    ]

    if any(
        phrase in query_lower
        for phrase in profile_phrases
    ):
        search_query = (
            "Maya professional summary work experience "
            "customer operations AI content quality "
            "education training technical skills "
            "data analytics projects"
        )

    embedding_model = manager.catalog.get_model(
        EMBEDDING_MODEL_NAME
    )

    embedding_model.download()
    embedding_model.load()

    try:
        client = embedding_model.get_embedding_client()

        response = client.generate_embedding(search_query)
        query_embedding = response.data[0].embedding

        return find_general_chunks(
            query_embedding,
            chunks,
            top_k=8,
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
                "language as the question. Keep the answer concise. "
                "When asked about qualifications or role fit, map "
                "documented candidate evidence to the role's required "
                "or preferred qualifications. Mention concrete skills, "
                "tools, metrics, and experience when supported. "
                "Do not treat career interests or preferences as proof "
                "of a qualification. Clearly distinguish required and "
                "preferred qualifications. Never describe a preferred "
                "qualification as required. Prioritize direct professional "
                "experience and concrete evidence over general statements. "
                "If the user asks for a professional background summary, "
                "describe the candidate's documented work experience, "
                "education, technical skills, and career transition. "
                "Do not restructure a background summary as a list of "
                "requirements, missing skills, or development gaps. "
                "If the question asks only for strengths or strongest "
                "qualifications, focus on strengths and do not add unrelated "
                "skill gaps. Clearly distinguish documented strengths from "
                "missing or developing skills when gaps are requested.\n\n"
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
                    "score": round(
                        result["score"],
                        4,
                    ),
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