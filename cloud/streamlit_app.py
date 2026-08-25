from pathlib import Path

import streamlit as st


st.set_page_config(
    page_title="CareerLens Cloud Demo",
    page_icon="🔎",
    layout="wide",
)


DOCUMENT_COUNTS = {
    "bi_analyst_role.txt": 10,
    "candidate_profile.txt": 14,
    "customer_insights_role.txt": 10,
    "data_analyst_role.txt": 10,
    "interview_guide.txt": 20,
    "skills_roadmap.txt": 29,
}


DEMO_ANSWERS = {
    "What are Maya's strongest qualifications for the Customer Insights Analyst role?": {
        "answer": """
Maya’s strongest qualifications for the Customer Insights Analyst role are:

1. **Customer operations experience:** She professionally handled approximately 350 customer contacts per week.

2. **Operational KPI experience:** She monitored handling time, response time, customer satisfaction, contact volume, and quality scores.

3. **Quality assurance:** Her customer-service quality score was consistently close to 99 percent, and she later reviewed AI-generated outputs for accuracy and consistency.

4. **Relevant tools:** She has used SQL, Python, Power BI, Looker Studio, Google Sheets, Jira, and a customer relationship management system.

5. **Stakeholder communication:** She can translate operational problems into measurable questions and present findings to non-technical stakeholders.

These qualifications create a strong connection between her previous customer experience and the analytical responsibilities of the role.
""",
        "sources": [
            "candidate_profile.txt",
            "customer_insights_role.txt",
        ],
    },
    "How should Maya prepare for the Junior Data Analyst interview?": {
        "answer": """
Maya should focus on the following areas:

1. **SQL reasoning:** Practice joins, grouping, filtering, subqueries, and common table expressions.

2. **Data cleaning:** Prepare to explain how she identifies missing, inconsistent, or unexpected data.

3. **Metric selection:** Practice choosing KPIs that answer operational and customer-related business questions.

4. **Chart interpretation:** Review how to explain trends and visualizations clearly.

5. **Project examples:** Select examples demonstrating Python, SQL, Power BI, reporting, and customer-data analysis.

6. **Communication:** Practice presenting technical findings to a non-technical stakeholder.

7. **Behavioral preparation:** Prepare examples showing problem-solving, teamwork, attention to detail, and quality assurance.
""",
        "sources": [
            "candidate_profile.txt",
            "data_analyst_role.txt",
            "interview_guide.txt",
        ],
    },
    "What are Maya's main gaps for the Business Intelligence Analyst role?": {
        "answer": """
Maya’s main gaps for the Business Intelligence Analyst role are:

1. She does not yet have dedicated professional employment as a Data Analyst or BI Analyst.

2. Her Power BI and DAX experience is currently portfolio-level rather than advanced professional BI ownership.

3. Her SQL knowledge does not yet fully cover the advanced level expected by the role.

4. She needs more experience with dimensional modelling, star schemas, and semantic-model ownership.

5. Her cloud-platform, automated ETL, and data-warehouse experience is limited.

The role is therefore a longer-term target. Junior Data Analyst and Customer Insights Analyst positions are more realistic matches for her current evidence.
""",
        "sources": [
            "candidate_profile.txt",
            "bi_analyst_role.txt",
            "skills_roadmap.txt",
        ],
    },
    "What is Maya's expected salary?": {
        "answer": """
The available documents do not contain Maya’s expected salary.

CareerLens does not invent missing information, so an exact salary expectation cannot be provided from the current knowledge base.
""",
        "sources": [],
    },
}


FIT_RESULTS = [
    {
        "role": "Customer Insights Analyst",
        "score": 100.0,
        "verdict": "STRONG",
        "summary": (
            "Strong evidence in customer operations, operational KPIs, "
            "reporting, SQL, dashboard tools, quality assurance, and "
            "stakeholder communication."
        ),
    },
    {
        "role": "Junior Data Analyst",
        "score": 97.1,
        "verdict": "STRONG",
        "summary": (
            "Strong evidence in SQL, Python, data cleaning, statistics, "
            "dashboard development, communication, and attention to detail."
        ),
    },
    {
        "role": "Business Intelligence Analyst",
        "score": 24.0,
        "verdict": "WEAK",
        "summary": (
            "The role requires more advanced professional Power BI, SQL, "
            "dimensional modelling, cloud-platform, and ETL experience."
        ),
    },
]


st.title("CareerLens Local")
st.caption("Privacy-first RAG assistant for career documents")

st.info(
    "☁️ This public version demonstrates CareerLens with prepared examples. "
    "The complete version runs Foundry Local embeddings and language-model "
    "inference privately on a Windows device."
)

qa_tab, fit_tab, knowledge_tab = st.tabs(
    [
        "💬 Document Q&A",
        "📊 Role Fit Analysis",
        "📚 Knowledge Base",
    ]
)


with qa_tab:
    st.header("Ask the career knowledge base")

    st.write(
        "Select a demonstration question about the candidate profile, "
        "job requirements, interview preparation, or documented skill gaps."
    )

    question = st.selectbox(
        "Your question",
        list(DEMO_ANSWERS),
    )

    if st.button(
        "Ask CareerLens",
        type="primary",
        use_container_width=True,
    ):
        result = DEMO_ANSWERS[question]

        st.subheader("Answer")
        st.markdown(result["answer"])

        st.subheader("Sources")

        if result["sources"]:
            for source in result["sources"]:
                st.code(source, language=None)
        else:
            st.caption(
                "No supporting source was found for the requested information."
            )


with fit_tab:
    st.header("Evidence-based role comparison")

    st.info(
        "Coverage scores are not hiring probabilities. They show how much "
        "of the configured job criteria is supported by documented evidence."
    )

    st.success(
        "Strongest evidence match: Customer Insights Analyst"
    )

    columns = st.columns(3)

    for column, result in zip(columns, FIT_RESULTS):
        with column:
            st.metric(
                result["role"],
                f'{result["score"]:.1f}%',
            )
            st.write(f'**{result["verdict"]}**')

    for result in FIT_RESULTS:
        label = (
            f'{result["role"]} — '
            f'{result["score"]:.1f}% '
            f'({result["verdict"]})'
        )

        with st.expander(label):
            st.write(result["summary"])


with knowledge_tab:
    st.header("Indexed career documents")

    first_column, second_column = st.columns(2)

    first_column.metric(
        "Indexed documents",
        len(DOCUMENT_COUNTS),
    )

    second_column.metric(
        "Knowledge chunks",
        sum(DOCUMENT_COUNTS.values()),
    )

    st.subheader("Document inventory")

    for filename, chunk_count in DOCUMENT_COUNTS.items():
        st.write(
            f"- `{filename}` — {chunk_count} chunks"
        )

    st.caption(
        "The complete local application stores embeddings in SQLite and "
        "retrieves evidence with the qwen3-embedding model."
    )


st.divider()

st.caption(
    "CareerLens is an educational portfolio project. "
    "It does not make hiring decisions."
)