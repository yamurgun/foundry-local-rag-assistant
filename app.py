from collections import Counter
import json
import os
from pathlib import Path
import subprocess
import sys

import streamlit as st

from database import load_chunks
from fit_engine import ROLES, calculate_role_fit

st.set_page_config(
    page_title="CareerLens Local",
    page_icon="🔎",
    layout="wide",
)


st.markdown(
    """
    <style>
        .block-container {
            max-width: 1200px;
            padding-top: 2rem;
            padding-bottom: 3rem;
        }

        .main-title {
            font-size: 2.7rem;
            font-weight: 750;
            margin-bottom: 0.2rem;
        }

        .subtitle {
            color: #667085;
            font-size: 1.05rem;
            margin-bottom: 1.5rem;
        }

        .privacy-box {
            padding: 0.85rem 1rem;
            border-radius: 0.75rem;
            background-color: #eef4ff;
            border: 1px solid #c7d7fe;
            margin-bottom: 1.5rem;
        }
    </style>
    """,
    unsafe_allow_html=True,
)


@st.cache_resource

def run_qa_backend(query):
    backend_path = (
        Path(__file__).parent / "qa_backend.py"
    )

    environment = os.environ.copy()
    environment["PYTHONUTF8"] = "1"

    completed_process = subprocess.run(
        [
            sys.executable,
            str(backend_path),
            query,
        ],
        capture_output=True,
        text=True,
        encoding="utf-8",
        env=environment,
        timeout=240,
        check=False,
    )

    if completed_process.returncode != 0:
        error_message = (
            completed_process.stderr.strip()
            or completed_process.stdout.strip()
            or "Unknown backend error"
        )

        raise RuntimeError(error_message)

    result_prefix = "__CAREERLENS_RESULT__"

    for output_line in reversed(
        completed_process.stdout.splitlines()
    ):
        if output_line.startswith(result_prefix):
            json_text = output_line.removeprefix(
                result_prefix
            )

            return json.loads(json_text)

    raise RuntimeError(
        "The backend finished without returning a result."
    )


def run_role_fit_analysis():
    results = [
        calculate_role_fit(role_name, role)
        for role_name, role in ROLES.items()
    ]

    return sorted(
        results,
        key=lambda result: result["score"],
        reverse=True,
    )


def display_criteria(title, criteria, success):
    st.markdown(f"**{title}**")

    if not criteria:
        st.caption("None")
        return

    icon = "✅" if success else "⚠️"

    for criterion in criteria:
        skill_name = criterion["skill"].replace(
            "_",
            " ",
        ).title()

        st.markdown(
            f"{icon} **{skill_name}:** "
            f"{criterion['candidate_value']}/"
            f"{criterion['minimum_value']}"
        )

        st.caption(criterion["evidence"])


st.markdown(
    '<div class="main-title">CareerLens Local</div>',
    unsafe_allow_html=True,
)

st.markdown(
    '<div class="subtitle">'
    "Privacy-first local RAG assistant for career documents"
    "</div>",
    unsafe_allow_html=True,
)

st.markdown(
    """
    <div class="privacy-box">
        🔒 Documents, embeddings, retrieval, and language-model
        inference run locally on the device.
    </div>
    """,
    unsafe_allow_html=True,
)


qa_tab, fit_tab, knowledge_tab = st.tabs(
    [
        "💬 Document Q&A",
        "📊 Role Fit Analysis",
        "📚 Knowledge Base",
    ]
)


with qa_tab:
    st.subheader("Ask the career knowledge base")

    st.write(
        "Ask about the candidate profile, job requirements, "
        "interview preparation, or the skills roadmap."
    )

    query = st.text_input(
        "Your question",
        placeholder=(
            "Example: How should Maya prepare for "
            "the Junior Data Analyst interview?"
        ),
    )

    ask_button = st.button(
        "Ask CareerLens",
        type="primary",
        use_container_width=True,
    )

    if ask_button:
        if not query.strip():
            st.warning("Please enter a question.")
        else:
            try:
                with st.spinner(
                    "Searching documents and running "
                    "the local model..."
                ):
                    payload = run_qa_backend(
                        query.strip()
                    )

                st.markdown("### Answer")
                st.write(payload["answer"])

                st.markdown("### Sources")

                if payload["sources"]:
                    for source in payload["sources"]:
                        st.code(source, language=None)
                else:
                    st.caption(
                        "No supporting source was found."
                    )

                if payload["evidence"]:
                    with st.expander(
                        "View retrieved evidence"
                    ):
                        for evidence in payload["evidence"]:
                            st.markdown(
                                f"**{evidence['source']}** "
                                f"— score "
                                f"{evidence['score']:.3f}"
                            )

                            st.write(
                                evidence["content"]
                            )

                            st.divider()

            except subprocess.TimeoutExpired:
                st.error(
                    "The local model exceeded the "
                    "four-minute time limit."
                )

            except Exception as error:
                st.error(
                    "The local backend could not "
                    "complete the request."
                )

                st.exception(error)

with fit_tab:
    st.subheader("Evidence-based role comparison")

    st.info(
        "Coverage scores are not hiring probabilities. "
        "They show how much of the configured job criteria "
        "is supported by documented candidate evidence."
    )

    fit_results = run_role_fit_analysis()
    strongest_match = fit_results[0]

    st.success(
        f"Strongest evidence match: "
        f"{strongest_match['role']}"
    )

    columns = st.columns(len(fit_results))

    for column, result in zip(columns, fit_results):
        with column:
            st.metric(
                result["role"],
                f"{result['score']:.1f}%",
                result["verdict"],
            )

    for result in fit_results:
        with st.expander(
            f"{result['role']} — "
            f"{result['score']:.1f}% "
            f"({result['verdict']})"
        ):
            left_column, right_column = st.columns(2)

            with left_column:
                display_criteria(
                    "Matched required qualifications",
                    result["matched_required"],
                    success=True,
                )

                display_criteria(
                    "Matched preferred qualifications",
                    result["matched_preferred"],
                    success=True,
                )

            with right_column:
                display_criteria(
                    "Missing required qualifications",
                    result["missing_required"],
                    success=False,
                )

                display_criteria(
                    "Missing preferred qualifications",
                    result["missing_preferred"],
                    success=False,
                )

            st.caption(
                f"Source: {result['source']}"
            )


with knowledge_tab:
    st.subheader("Indexed local documents")

    knowledge_chunks = load_chunks()
    source_counts = Counter(
        chunk["source"]
        for chunk in knowledge_chunks
    )

    metric_column_1, metric_column_2 = st.columns(2)

    metric_column_1.metric(
        "Indexed documents",
        len(source_counts),
    )

    metric_column_2.metric(
        "Knowledge chunks",
        len(knowledge_chunks),
    )

    st.markdown("### Document inventory")

    for source, count in sorted(source_counts.items()):
        st.markdown(
            f"- **{source}** — {count} chunks"
        )