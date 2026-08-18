import math

from foundry_local_sdk import Configuration, FoundryLocalManager

from database import load_chunks


TOP_K = 8
MAX_CHUNKS_PER_SOURCE = 2
COMPARISON_CHUNKS_PER_SOURCE = 2


def cosine_similarity(vector_a, vector_b):
    dot_product = sum(
        value_a * value_b
        for value_a, value_b in zip(vector_a, vector_b)
    )

    magnitude_a = math.sqrt(
        sum(value * value for value in vector_a)
    )

    magnitude_b = math.sqrt(
        sum(value * value for value in vector_b)
    )

    if magnitude_a == 0 or magnitude_b == 0:
        return 0.0

    return dot_product / (magnitude_a * magnitude_b)


def score_chunks(query_embedding, chunks):
    results = []

    for chunk in chunks:
        results.append(
            {
                "score": cosine_similarity(
                    query_embedding,
                    chunk["embedding"],
                ),
                "chunk": chunk,
            }
        )

    results.sort(
        key=lambda result: result["score"],
        reverse=True,
    )

    return results


def find_general_chunks(query_embedding, chunks, top_k=TOP_K):
    ranked_results = score_chunks(query_embedding, chunks)

    selected_results = []
    source_counts = {}

    for result in ranked_results:
        source = result["chunk"]["source"]
        current_count = source_counts.get(source, 0)

        if current_count >= MAX_CHUNKS_PER_SOURCE:
            continue

        selected_results.append(result)
        source_counts[source] = current_count + 1

        if len(selected_results) == top_k:
            break

    return selected_results


def select_section_chunks(
    query_embedding,
    source_chunks,
    section_heading,
    limit=1,
):
    matching_chunks = [
        chunk
        for chunk in source_chunks
        if chunk["content"].startswith(section_heading)
    ]

    if not matching_chunks:
        return []

    ranked_matches = score_chunks(
        query_embedding,
        matching_chunks,
    )

    return ranked_matches[:limit]


def find_role_comparison_chunks(query_embedding, chunks):
    selected_results = []

    candidate_chunks = [
        chunk
        for chunk in chunks
        if chunk["source"] == "candidate_profile.txt"
    ]

    candidate_sections = (
        ("PROFESSIONAL SUMMARY", 1),
        ("TECHNICAL SKILLS", 2),
        ("PROFESSIONAL EXPERIENCE: CUSTOMER OPERATIONS", 1),
        ("PROFESSIONAL EXPERIENCE: AI CONTENT QUALITY", 1),
        ("CURRENT DEVELOPMENT AREAS", 1),
    )

    for section_heading, limit in candidate_sections:
        selected_results.extend(
            select_section_chunks(
                query_embedding,
                candidate_chunks,
                section_heading,
                limit,
            )
        )

    role_sources = sorted(
        {
            chunk["source"]
            for chunk in chunks
            if chunk["source"].endswith("_role.txt")
        }
    )

    role_sections = (
        "ROLE OVERVIEW",
        "REQUIRED QUALIFICATIONS",
        "PREFERRED QUALIFICATIONS",
    )

    for source in role_sources:
        source_chunks = [
            chunk
            for chunk in chunks
            if chunk["source"] == source
        ]

        for section_heading in role_sections:
            selected_results.extend(
                select_section_chunks(
                    query_embedding,
                    source_chunks,
                    section_heading,
                    limit=1,
                )
            )

    return selected_results

def is_role_comparison_question(query):
    normalized_query = query.lower()

    comparison_phrases = (
        "which role",
        "strongest match",
        "best match",
        "compare the roles",
        "most suitable role",
        "hangi rol",
        "en uygun pozisyon",
        "en güçlü eşleşme",
        "rolleri karşılaştır",
    )

    return any(
        phrase in normalized_query
        for phrase in comparison_phrases
    )


def main():
    chunks = load_chunks()

    if not chunks:
        print(
            "Veritabanında bilgi bulunamadı. "
            "Önce build_index.py çalıştırın."
        )
        return

    print(f"SQLite'tan {len(chunks)} bilgi parçası yüklendi.")

    config = Configuration(app_name="careerlens_retrieval")
    FoundryLocalManager.initialize(config)
    manager = FoundryLocalManager.instance

    model = manager.catalog.get_model("qwen3-embedding-0.6b")

    model.download(
        lambda progress: print(
            f"\rEmbedding modeli hazırlanıyor: %{progress:.1f}",
            end="",
            flush=True,
        )
    )

    print("\nModel yükleniyor...")
    model.load()

    try:
        embedding_client = model.get_embedding_client()

        query = input("\nSorunuzu yazın: ").strip()

        if not query:
            print("Boş soru gönderilemez.")
            return

        query_response = embedding_client.generate_embedding(query)
        query_embedding = query_response.data[0].embedding

        if is_role_comparison_question(query):
            print("\nSorgu türü: Rol karşılaştırması")
            results = find_role_comparison_chunks(
                query_embedding,
                chunks,
            )
        else:
            print("\nSorgu türü: Genel belge araması")
            results = find_general_chunks(
                query_embedding,
                chunks,
            )

        print("\nSeçilen bilgi parçaları:")

        for position, result in enumerate(results, start=1):
            chunk = result["chunk"]

            print("\n" + "=" * 70)
            print(f"Sonuç: {position}")
            print(f"Benzerlik skoru: {result['score']:.4f}")
            print(f"Kaynak: {chunk['source']}")
            print(f"Metin: {chunk['content']}")

    finally:
        model.unload()
        print("\nEmbedding modeli güvenli şekilde kapatıldı.")


if __name__ == "__main__":
    main()