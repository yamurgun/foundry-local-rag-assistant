from foundry_local_sdk import Configuration, FoundryLocalManager

from database import load_chunks
from retrieval import (
    find_general_chunks,
    find_role_comparison_chunks,
    is_role_comparison_question,
)


EMBEDDING_MODEL_NAME = "qwen3-embedding-0.6b"
CHAT_MODEL_NAME = "phi-4-mini"


def build_context(results):
    context_parts = []

    for result in results:
        chunk = result["chunk"]

        context_parts.append(
            f"[Source: {chunk['source']}]\n"
            f"{chunk['content']}"
        )

    return "\n\n---\n\n".join(context_parts)


def retrieve_context(manager, query, chunks):
    embedding_model = manager.catalog.get_model(
        EMBEDDING_MODEL_NAME
    )

    embedding_model.download(
        lambda progress: print(
            f"\rEmbedding modeli hazırlanıyor: %{progress:.1f}",
            end="",
            flush=True,
        )
    )

    print("\nEmbedding modeli yükleniyor...")
    embedding_model.load()

    try:
        embedding_client = (
            embedding_model.get_embedding_client()
        )

        query_response = (
            embedding_client.generate_embedding(query)
        )

        query_embedding = query_response.data[0].embedding

        if is_role_comparison_question(query):
            print("Sorgu modu: Rol karşılaştırması")

            results = find_role_comparison_chunks(
                query_embedding,
                chunks,
            )
        else:
            print("Sorgu modu: Genel belge araması")

            results = find_general_chunks(
                query_embedding,
                chunks,
            )

        return results

    finally:
        embedding_model.unload()
        print("Embedding modeli kapatıldı.")


def generate_answer(manager, query, results):
    context = build_context(results)

    chat_model = manager.catalog.get_model(
        CHAT_MODEL_NAME
    )

    chat_model.download(
        lambda progress: print(
            f"\rSohbet modeli hazırlanıyor: %{progress:.1f}",
            end="",
            flush=True,
        )
    )

    print("\nSohbet modeli yükleniyor...")
    chat_model.load()

    messages = [
        {
            "role": "system",
            "content": (
                "You are CareerLens, a precise career analysis "
                "assistant. Use only the supplied context. "
                "Do not invent qualifications, experience, job "
                "requirements, salary, or company information. "
                "For role-comparison questions, compare every role "
                "before selecting the strongest match. Treat every "
                "source file as independent. Never transfer a requirement "
                "from one job file to another job. Distinguish between "
                "having a skill and lacking professional experience with "
                "that skill. Explain matching evidence and genuine gaps. "
                "Cite the supporting filename immediately after each claim "
                "using square brackets. "
                "Do not use similarity scores as evidence. "
                "Answer in the same language as the user's question. "
                "If the context is insufficient, clearly say so.\n\n"
                f"CONTEXT:\n{context}"
            ),
        },
        {
            "role": "user",
            "content": query,
        },
    ]

    print("\nCareerLens cevabı:\n")

    try:
        for chunk in chat_model.get_chat_client().complete_streaming_chat(
            messages
        ):
            if not chunk.choices:
                continue

            content = chunk.choices[0].delta.content

            if content:
                print(content, end="", flush=True)

        print()

    finally:
        chat_model.unload()
        print("\nSohbet modeli kapatıldı.")


def main():
    chunks = load_chunks()

    if not chunks:
        print(
            "Veritabanında bilgi bulunamadı. "
            "Önce build_index.py çalıştırın."
        )
        return

    query = input("CareerLens sorunuzu yazın: ").strip()

    if not query:
        print("Boş soru gönderilemez.")
        return

    config = Configuration(app_name="careerlens_cli")
    FoundryLocalManager.initialize(config)
    manager = FoundryLocalManager.instance

    results = retrieve_context(
        manager,
        query,
        chunks,
    )

    generate_answer(
        manager,
        query,
        results,
    )

    print("\nKullanılan kaynaklar:")

    used_sources = sorted(
        {
            result["chunk"]["source"]
            for result in results
        }
    )

    for source in used_sources:
        print(f"- {source}")


if __name__ == "__main__":
    main()