from foundry_local_sdk import Configuration, FoundryLocalManager

from database import load_chunks


CHAT_MODEL_NAME = "phi-4-mini"

CANDIDATE_SECTIONS = (
    "PROFESSIONAL SUMMARY",
    "EDUCATION AND TRAINING",
    "TECHNICAL SKILLS",
    "PROFESSIONAL EXPERIENCE: CUSTOMER OPERATIONS",
    "PROFESSIONAL EXPERIENCE: AI CONTENT QUALITY",
    "PROJECT: AIRLINE DELAY ANALYSIS",
    "PROJECT: E-COMMERCE ANALYSIS",
    "PROJECT: FINANCIAL TIME SERIES",
    "COMMUNICATION AND LANGUAGE SKILLS",
    "CURRENT DEVELOPMENT AREAS",
)

ROLE_SECTIONS = (
    "ROLE OVERVIEW",
    "REQUIRED QUALIFICATIONS",
    "PREFERRED QUALIFICATIONS",
)


def select_sections(chunks, source, section_headings):
    return [
        chunk
        for chunk in chunks
        if (
            chunk["source"] == source
            and chunk["content"].startswith(section_headings)
        )
    ]


def format_context(chunks):
    return "\n\n".join(
        f"[Source: {chunk['source']}]\n{chunk['content']}"
        for chunk in chunks
    )


def complete_chat(client, messages):
    response_parts = []

    for chunk in client.complete_streaming_chat(messages):
        if not chunk.choices:
            continue

        content = chunk.choices[0].delta.content

        if content:
            response_parts.append(content)

    return "".join(response_parts).strip()


def evaluate_role(
    client,
    candidate_context,
    role_source,
    role_context,
):
    messages = [
        {
            "role": "system",
            "content": (
                "You are evaluating one candidate against one job. "
                "Use only the supplied candidate and job evidence. "
                "Do not use general knowledge or invent experience. "
                "Do not consider any other job.\n\n"
                "Evidence rules:\n"
                "1. Required qualifications are mandatory.\n"
                "2. Preferred qualifications are beneficial but optional.\n"
                "3. Training or portfolio experience does not equal "
                "professional experience.\n"
                "4. Having basic or working knowledge does not equal "
                "advanced proficiency.\n"
                "5. If evidence is missing, write 'Not evidenced'.\n"
                "6. Do not transfer a requirement from another role.\n\n"
                "Return exactly these sections:\n"
                "MATCHED REQUIRED QUALIFICATIONS\n"
                "MISSING OR WEAK REQUIRED QUALIFICATIONS\n"
                "MATCHED PREFERRED QUALIFICATIONS\n"
                "IMPORTANT RISKS\n"
                "FIT VERDICT: STRONG, MODERATE, or WEAK\n"
                "SHORT REASON\n\n"
                f"CANDIDATE EVIDENCE:\n{candidate_context}\n\n"
                f"JOB SOURCE: {role_source}\n"
                f"JOB EVIDENCE:\n{role_context}"
            ),
        },
        {
            "role": "user",
            "content": (
                f"Evaluate the candidate only for {role_source}. "
                "Keep the assessment factual and concise."
            ),
        },
    ]

    return complete_chat(client, messages)


def compare_assessments(client, query, assessments):
    assessment_text = "\n\n".join(
        f"===== {source} =====\n{assessment}"
        for source, assessment in assessments.items()
    )

    messages = [
        {
            "role": "system",
            "content": (
                "You are comparing three completed job-fit assessments. "
                "Use only the assessments below. Do not reintroduce facts "
                "that are not present in them.\n\n"
                "Decision rules:\n"
                "1. Missing mandatory qualifications must carry more "
                "weight than missing preferred qualifications.\n"
                "2. A role designed for an early-career candidate should "
                "not be treated as requiring senior-level experience.\n"
                "3. Do not confuse academic, portfolio, or foundational "
                "experience with professional advanced experience.\n"
                "4. Compare all roles before selecting one.\n"
                "5. Cite the relevant source filename in square brackets "
                "after every role-specific claim.\n\n"
                "Return these sections:\n"
                "STRONGEST MATCH\n"
                "WHY IT IS THE STRONGEST MATCH\n"
                "COMPARISON WITH THE OTHER ROLES\n"
                "REMAINING GAPS\n\n"
                f"ROLE ASSESSMENTS:\n{assessment_text}"
            ),
        },
        {
            "role": "user",
            "content": query,
        },
    ]

    return complete_chat(client, messages)


def main():
    chunks = load_chunks()

    if not chunks:
        print(
            "Veritabanında bilgi bulunamadı. "
            "Önce build_index.py çalıştırın."
        )
        return

    query = input("Karşılaştırma sorunuzu yazın: ").strip()

    if not query:
        print("Boş soru gönderilemez.")
        return

    candidate_chunks = select_sections(
        chunks,
        "candidate_profile.txt",
        CANDIDATE_SECTIONS,
    )

    candidate_context = format_context(candidate_chunks)

    role_sources = sorted(
        {
            chunk["source"]
            for chunk in chunks
            if chunk["source"].endswith("_role.txt")
        }
    )

    config = Configuration(
        app_name="careerlens_role_comparison"
    )

    FoundryLocalManager.initialize(config)
    manager = FoundryLocalManager.instance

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
    client = chat_model.get_chat_client()

    try:
        assessments = {}

        for position, role_source in enumerate(
            role_sources,
            start=1,
        ):
            print(
                f"\n[{position}/{len(role_sources)}] "
                f"{role_source} değerlendiriliyor..."
            )

            role_chunks = select_sections(
                chunks,
                role_source,
                ROLE_SECTIONS,
            )

            role_context = format_context(role_chunks)

            assessment = evaluate_role(
                client,
                candidate_context,
                role_source,
                role_context,
            )

            assessments[role_source] = assessment

            print(f"\n--- {role_source} ara değerlendirmesi ---")
            print(assessment)

        print("\n[Final] Üç rol karşılaştırılıyor...")

        final_answer = compare_assessments(
            client,
            query,
            assessments,
        )

        print("\nCareerLens final cevabı:\n")
        print(final_answer)

        print("\nKullanılan kaynaklar:")
        print("- candidate_profile.txt")

        for role_source in role_sources:
            print(f"- {role_source}")

    finally:
        chat_model.unload()
        print("\nSohbet modeli güvenli şekilde kapatıldı.")


if __name__ == "__main__":
    main()