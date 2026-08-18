from pathlib import Path


DATA_DIRECTORY = Path(__file__).parent / "data"
MAX_CHUNK_WORDS = 120
CHUNK_OVERLAP_WORDS = 20


def is_section_heading(text):
    return (
        text.isupper()
        and len(text.split()) <= 10
        and len(text) <= 100
    )


def split_long_section(section_heading, section_text):
    words = section_text.split()

    if not words:
        return []

    chunks = []
    start_index = 0

    while start_index < len(words):
        end_index = start_index + MAX_CHUNK_WORDS
        chunk_words = words[start_index:end_index]

        chunks.append(
            f"{section_heading}\n{' '.join(chunk_words)}"
        )

        if end_index >= len(words):
            break

        start_index = end_index - CHUNK_OVERLAP_WORDS

    return chunks


def split_document_into_sections(text):
    blocks = [
        block.strip()
        for block in text.split("\n\n")
        if block.strip()
    ]

    if not blocks:
        return None, []

    document_title = blocks[0]
    sections = []

    current_heading = "GENERAL INFORMATION"
    current_paragraphs = []

    for block in blocks[1:]:
        if is_section_heading(block):
            if current_paragraphs:
                sections.append(
                    (
                        current_heading,
                        "\n\n".join(current_paragraphs),
                    )
                )

            current_heading = block
            current_paragraphs = []
        else:
            current_paragraphs.append(block)

    if current_paragraphs:
        sections.append(
            (
                current_heading,
                "\n\n".join(current_paragraphs),
            )
        )

    return document_title, sections


def load_text_documents():
    chunks = []

    for file_path in sorted(DATA_DIRECTORY.glob("*.txt")):
        text = file_path.read_text(encoding="utf-8")

        document_title, sections = split_document_into_sections(text)

        if not document_title:
            continue

        chunk_index = 0

        for section_heading, section_text in sections:
            section_chunks = split_long_section(
                section_heading,
                section_text,
            )

            for content in section_chunks:
                chunks.append(
                    {
                        "source": file_path.name,
                        "title": document_title,
                        "chunk_index": chunk_index,
                        "content": content,
                    }
                )

                chunk_index += 1

    return chunks


def main():
    chunks = load_text_documents()

    print(f"Okunan bilgi parçası sayısı: {len(chunks)}")

    for chunk in chunks:
        print("\n" + "-" * 60)
        print(f"Kaynak: {chunk['source']}")
        print(f"Parça: {chunk['chunk_index']}")
        print(chunk["content"])


if __name__ == "__main__":
    main()