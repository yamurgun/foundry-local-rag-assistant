from foundry_local_sdk import Configuration, FoundryLocalManager


def main():
    print("Foundry Local başlatılıyor...")

    config = Configuration(app_name="local_rag_assistant")
    FoundryLocalManager.initialize(config)
    manager = FoundryLocalManager.instance

    print("Embedding modeli hazırlanıyor...")

    model = manager.catalog.get_model("qwen3-embedding-0.6b")

    model.download(
        lambda progress: print(
            f"\rModel indiriliyor: %{progress:.1f}",
            end="",
            flush=True,
        )
    )

    print("\nModel yükleniyor...")
    model.load()

    client = model.get_embedding_client()
    response = client.generate_embedding(
        "Bu, yerel RAG projemiz için hazırlanan ilk test cümlesidir."
    )

    embedding = response.data[0].embedding

    print("Test başarılı!")
    print(f"Embedding boyutu: {len(embedding)}")

    model.unload()
    print("Model güvenli şekilde kapatıldı.")


if __name__ == "__main__":
    main()