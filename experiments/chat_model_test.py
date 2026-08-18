from foundry_local_sdk import Configuration, FoundryLocalManager


def main():
    print("Foundry Local başlatılıyor...")

    config = Configuration(app_name="local_rag_chat_test")
    FoundryLocalManager.initialize(config)
    manager = FoundryLocalManager.instance

    print("Sohbet modeli hazırlanıyor...")
    model = manager.catalog.get_model("phi-3.5-mini")

    model.download(
        lambda progress: print(
            f"\rModel indiriliyor: %{progress:.1f}",
            end="",
            flush=True,
        )
    )

    print("\nModel yükleniyor...")
    model.load()
    client = model.get_chat_client()

    messages = [
    {
        "role": "system",
        "content": (
            "Use only the context below. "
            "Answer in Turkish using exactly one short sentence. "
            "Do not add information that is not in the context.\n\n"
            "Context: Retrieval-Augmented Generation (RAG) is a method "
            "that retrieves relevant information from documents and gives "
            "that information to a language model before it generates an answer."
        ),
    },
    {
        "role": "user",
        "content": "RAG nedir?",
    },    ]

    print("Modelin cevabı: ", end="", flush=True)

    for chunk in client.complete_streaming_chat(messages):
        if not chunk.choices:
            continue

        content = chunk.choices[0].delta.content

        if content:
            print(content, end="", flush=True)

    print()
    model.unload()
    print("Model güvenli şekilde kapatıldı.")


if __name__ == "__main__":
    main()