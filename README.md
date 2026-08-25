# CareerLens Local

CareerLens Local is a privacy-first, locally running RAG assistant for career documents. It analyzes a fictional candidate profile, job descriptions, interview guidance, and a skills roadmap without sending documents to an external AI service.

The application combines semantic document retrieval, local language-model inference, deterministic role-fit analysis, and a Streamlit interface.

## Live Demo

[Open the CareerLens Cloud Demo](https://careerlens-local-demo.streamlit.app/)

> **Deployment note:** The public Streamlit application is a lightweight demonstration with prepared examples. The complete CareerLens application runs embeddings, retrieval, SQLite storage, and language-model inference locally on a Windows device using Microsoft Foundry Local.

The cloud demo includes:

- Document-based career Q&A examples
- Evidence-based role fit analysis
- Indexed knowledge-base overview
- Source attribution
- Unsupported-question handling

## Features

- Local document question answering
- Evidence-based role comparison
- Deterministic qualification coverage scores
- Source-aware semantic retrieval
- Interview preparation guidance
- Career skills roadmap support
- Visible source citations and retrieved evidence
- Fully local model execution with Foundry Local
- SQLite-based vector and document storage
- Automated tests for routing and role ranking

## Use Case

CareerLens helps answer questions such as:

- Which role is the strongest match for the candidate?
- What are the candidate's strongest qualifications?
- Which required skills are missing?
- How should the candidate prepare for an interview?
- What should the candidate learn next?
- Which documents support the generated answer?

The included dataset represents a fictional junior analyst named Maya Demir and three target roles:

- Customer Insights Analyst
- Junior Data Analyst
- Business Intelligence Analyst

## Screenshots

### Grounded Document Q&A

CareerLens retrieves relevant local evidence, generates a grounded answer, and displays the supporting sources.

![CareerLens Document Q&A](assets/document-qa.png)

### Evidence-Based Role Fit Analysis

The deterministic fit engine compares documented candidate evidence with configured role criteria.

![CareerLens Role Fit Analysis](assets/role-fit-analysis.png)

## Application Sections

### Document Q&A

Users can ask natural-language questions about the candidate profile, job requirements, interview preparation, and development roadmap.

The system retrieves relevant document chunks and uses a local language model to generate a grounded answer.

### Role Fit Analysis

The deterministic fit engine compares documented candidate evidence with required and preferred qualifications.

Coverage scores represent how much of the configured job criteria is supported by documented evidence. They are not hiring probabilities.

### Knowledge Base

The interface displays the indexed documents and the number of knowledge chunks stored locally.

## Architecture

```text
Career documents
       |
       v
Section-aware chunking
       |
       v
Qwen3 embedding model
       |
       v
SQLite knowledge database
       |
       v
Semantic retrieval and source routing
       |
       v
Phi-3.5 Mini local language model
       |
       v
Grounded answer with sources
```

The role-fit module follows a separate deterministic path:

```text
Candidate evidence
       +
Configured job criteria
       |
       v
Evidence matching and weighted scoring
       |
       v
Role ranking, matched criteria, and skill gaps
```

## Technology Stack

- Python 3.12
- Microsoft Foundry Local
- Qwen3 Embedding 0.6B
- Phi-3.5 Mini
- Streamlit
- SQLite
- pytest
- Git

## Project Structure

```text
foundry-local-rag-assistant/
|
|-- app.py
|-- build_index.py
|-- database.py
|-- fit_engine.py
|-- ingest.py
|-- qa_backend.py
|-- rag_cli.py
|-- retrieval.py
|-- requirements.txt
|
|-- data/
|   |-- candidate_profile.txt
|   |-- customer_insights_role.txt
|   |-- data_analyst_role.txt
|   |-- bi_analyst_role.txt
|   |-- interview_guide.txt
|   `-- skills_roadmap.txt
|
|-- experiments/
|   |-- embedding_smoke_test.py
|   |-- chat_model_test.py
|   `-- llm_role_comparison_test.py
|
|-- tests/
|   |-- test_source_routing.py
|   `-- test_fit_engine.py
|
`-- storage/
    `-- knowledge.db
```

The `storage` directory is generated locally and is not committed to Git.

## Installation

### 1. Clone the repository

```powershell
git clone <repository-url>
cd foundry-local-rag-assistant
```

### 2. Create a virtual environment

```powershell
python -m venv .venv
```

### 3. Activate the environment

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\.venv\Scripts\Activate.ps1
```

### 4. Install dependencies

```powershell
python -m pip install -r requirements.txt
```

## Build the Knowledge Index

Before starting the application, create the local SQLite knowledge database:

```powershell
python build_index.py
```

This process:

1. Reads the documents in the `data` directory.
2. Splits them into section-aware chunks.
3. Generates local embeddings.
4. Stores the chunks and embeddings in SQLite.

## Run the Application

```powershell
python -m streamlit run app.py
```

Open the following address in a browser:

```text
http://localhost:8501
```

The first model execution may take longer because Foundry Local may need to prepare or download the model.

## Run the Tests

```powershell
python -m pytest tests -v
```

The automated tests verify:

- Role-specific source routing
- Interview-document routing
- Skills-roadmap routing
- General-question behavior
- Successful fit-engine execution
- Expected strongest role
- Stable role-ranking order

## Local Privacy

Career documents, embeddings, retrieval, and language-model inference run locally on the device.

This architecture is useful for career documents because resumes, candidate profiles, and evaluation notes may contain sensitive personal or professional information.

No cloud AI API key is required for answer generation.

## Current Role-Fit Results

Using the included fictional evidence configuration:

| Role | Evidence coverage | Verdict |
|---|---:|---|
| Customer Insights Analyst | 100.0% | Strong |
| Junior Data Analyst | 97.1% | Strong |
| Business Intelligence Analyst | 24.0% | Weak |

These values describe configured evidence coverage only. They do not predict recruitment outcomes.

## Limitations

- The included knowledge base contains a small fictional dataset.
- Role-fit scores depend on manually configured evidence rules and weights.
- Local inference speed depends on the available hardware.
- Small local language models may occasionally produce incomplete wording.
- The current version supports text documents rather than direct PDF or DOCX uploads.
- Generated answers should be reviewed before being used for real career decisions.

## Future Improvements

- PDF and DOCX document ingestion
- User document upload
- Configurable role criteria
- Answer streaming in the interface
- Retrieval evaluation dataset
- Additional automated tests
- Exportable career-gap report
- Multilingual interface support

## Evaluation

CareerLens was evaluated with both automated and manual tests.

The automated test suite currently contains nine checks covering source routing, profile-question routing, fit-engine execution, strongest-role selection, and ranking stability.

Manual evaluation includes:

- Answerable role questions
- Interview-preparation questions
- Skill-gap analysis
- General candidate-profile questions
- Unsupported-information handling
- Empty-query validation
- Offline execution
- Local response-time observations

See the complete [Evaluation Report](EVALUATION.md) for questions, expected behavior, actual results, sources, timings, and known limitations.

Run the automated evaluation with:

    python -m pytest tests -v

Latest automated result: **9 passed**

## Performance and Offline Behavior

After the required models have been downloaded once, document processing, embedding generation, retrieval, and language-model inference can run locally without a cloud AI API.

Offline execution was verified by disabling the computer's Wi-Fi connection, restarting the application, and generating a new answer from the local knowledge base.

On the test laptop, measured Q&A response times ranged from approximately one to three minutes. The main source of latency is loading the embedding and chat models inside a separate backend process. The deterministic Role Fit Analysis completes in under two seconds.

The first setup and model download require an Internet connection. Later inference can run offline while the models remain available in the local model cache.

## Design Decisions

- SQLite was selected because it provides lightweight, serverless, file-based local storage.
- Embeddings are stored as JSON-serialized vectors for simplicity and transparency.
- Section-aware chunking preserves document headings and related content.
- Role-specific source routing reduces irrelevant retrieval results.
- A similarity threshold helps prevent unsupported answers.
- Language-model inference runs in a separate subprocess to avoid Streamlit event-loop conflicts.
- Role-fit scoring is deterministic so that coverage results remain stable across runs.
- Fit scores represent documented evidence coverage rather than hiring probability.

## References

CareerLens was developed with guidance from the following Microsoft resources:

- [What is Foundry Local?](https://learn.microsoft.com/en-us/azure/foundry-local/what-is-foundry-local)
- [Get started with Foundry Local](https://learn.microsoft.com/en-us/azure/foundry-local/get-started)
- [Tutorial: Build a RAG application](https://learn.microsoft.com/en-us/azure/foundry-local/tutorials/tutorial-build-rag-app)
- [Generate text embeddings with Foundry Local](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-generate-embeddings)
- [Foundry Local SDK reference](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current)
- [Foundry Local architecture overview](https://learn.microsoft.com/en-us/azure/foundry-local/concepts/foundry-local-architecture)

## Disclaimer

CareerLens is a portfolio and educational project. Its outputs are evidence summaries, not hiring decisions or professional recruitment guarantees.