from foundry_local_sdk import Configuration, FoundryLocalManager

from database import DATABASE_PATH, replace_chunks
from ingest import load_text_documents


def main():
    chunks = load_text_documents()

    if not chunks:
        print("İndekslenecek belge bulunamadı.")
        return

    print(f"{len(chunks)} bilgi parçası bulundu.")

    config = Configuration(app_name="local_rag_indexer")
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

        texts = [
            f"{chunk['title']}\n{chunk['content']}"
            for chunk in chunks
        ]

        print("Embeddingler oluşturuluyor...")
        response = embedding_client.generate_embeddings(texts)

        embeddings = [
            list(item.embedding)
            for item in response.data
        ]

        replace_chunks(chunks, embeddings)

        print(
            f"{len(chunks)} bilgi parçası SQLite'a kaydedildi."
        )
        print(f"Veritabanı: {DATABASE_PATH}")

    finally:
        model.unload()
        print("Embedding modeli güvenli şekilde kapatıldı.")


if __name__ == "__main__":
    main()