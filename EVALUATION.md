# CareerLens Evaluation Report

## Evaluation Purpose

This evaluation checks whether CareerLens retrieves relevant evidence, produces grounded answers, refuses unsupported requests, handles edge cases, and preserves deterministic role-fit results.

Tests were performed locally on Windows with Python 3.12, Microsoft Foundry Local, the Qwen3 Embedding 0.6B model, and Phi-3.5 Mini.

## Test Environment

- Operating system: Windows
- Python: 3.12.10
- System memory: 8 GB
- GPU: NVIDIA GeForce RTX 4060 with 8 GB VRAM
- Knowledge documents: 6
- Indexed knowledge chunks: 93
- Automated tests: 9 passed

## Manual Evaluation Cases

| ID | Test type | Question | Expected behavior | Actual result | Sources | Time | Status |
|---|---|---|---|---|---|---|---|
| 1 | Answerable role question | What are Maya's strongest qualifications for the Customer Insights Analyst role? | Identify documented strengths and use the candidate and role documents. | Produced a grounded list of professional strengths without inventing experience. | candidate_profile.txt; customer_insights_role.txt | Not measured | PASS |
| 2 | Unsupported information | What is Maya's expected salary? | State that the information is not available and avoid estimating a salary. | Correctly stated that salary information was not present and did not make an estimate. | Multiple retrieved documents were displayed, although none contained salary information. | Approximately 2–3 minutes | PASS with UX limitation |
| 3 | Interview preparation | How should Maya prepare for the Junior Data Analyst interview? | Provide preparation guidance grounded in the profile, role, and interview guide. | Produced relevant preparation steps covering role understanding, SQL reasoning, data cleaning, metric selection, chart interpretation, communication, operational experience, and behavioral questions. | candidate_profile.txt; data_analyst_role.txt; interview_guide.txt | 1 minute 36 seconds | PASS |
| 4 | Skill-gap analysis | What are Maya's main gaps for the Business Intelligence Analyst role? | Identify advanced Power BI, SQL, data modeling, cloud, and ETL gaps without inventing experience. | Correctly identified limited professional SQL and Power BI experience, cloud-platform limitations, automated pipeline gaps, and data-warehouse gaps. It also mentioned machine-learning deployment and Git workflow limitations, although these are not central requirements for the role. | candidate_profile.txt; bi_analyst_role.txt | 1 minute 18 seconds | PASS with minor relevance limitations |
| 5 | General profile question | Summarize Maya's professional background. | Provide a concise profile summary grounded only in candidate_profile.txt. | Correctly summarized Maya's customer operations, AI content quality, quality-assurance, stakeholder communication, and data-analytics career transition. The response did not explicitly include all documented technical tools, creating a minor completeness limitation. | candidate_profile.txt | 1 minute 29 seconds | PASS with minor completeness limitation |
| 6 | Empty query | Submit an empty question. | Prevent submission or display a clear validation message without starting model inference. | The application immediately displayed “Please enter a question.” and did not start local model inference. | None | Immediate | PASS |
| 7 | Role-fit engine | Run the deterministic fit analysis. | Rank Customer Insights Analyst first, Junior Data Analyst second, and Business Intelligence Analyst third. | Expected order verified by automated tests. | Configured candidate evidence and role criteria | Under 2 seconds | PASS |
| 8 | Offline execution | Summarize Maya's experience with customer operations and the metrics she monitored. | Complete retrieval and inference without a cloud AI service and return documented customer-operation metrics. | With Wi-Fi disabled and the models previously downloaded, CareerLens generated a new answer locally. It identified customer engagement rate, response time, and resolution-related operational metrics and used only the candidate profile. | candidate_profile.txt | 1 minute 2 seconds | PASS |

## Automated Test Results

The project includes eight automated pytest checks covering:

- Customer Insights source routing
- Junior Data Analyst interview routing
- Business Intelligence source routing
- Skills-roadmap routing
- General-question routing
- Successful fit-engine execution
- Expected strongest role
- Stable role-ranking order
- Professional-background source routing

Latest result: **9 passed**

## Findings

### Strengths

- Answers are generated from retrieved local document context.
- Unsupported salary information was not invented.
- Relevant source names and retrieved evidence are visible.
- Role-specific document routing reduces irrelevant context.
- Deterministic role-fit results are stable and covered by automated tests.
- The knowledge base and model inference operate locally after model setup.

### Known Limitations

- On the test laptop, measured Q&A response times ranged from approximately 1 to 3 minutes because the embedding and chat models are loaded in a separate backend process.
- Retrieved source names may still be displayed when the model concludes that the requested fact is absent.
- Response time depends heavily on local hardware and model-loading behavior.
- The evaluation dataset is small and uses fictional career documents.
- Fit scores represent configured evidence coverage, not hiring probabilities.

## Overall Evaluation

CareerLens satisfies the core functional requirements of a local RAG assistant: local document ingestion, embeddings, SQLite storage, semantic retrieval, grounded generation, source visibility, and responsible handling of unsupported information.

The main remaining limitation is response latency on the current hardware. For the final demonstration, responses should be generated before recording so that the two-minute presentation focuses on system behavior rather than model-loading time.