CANDIDATE_EVIDENCE = {
    "professional_analytics_years": {
        "value": 0,
        "evidence": (
            "No dedicated professional Data Analyst or BI Analyst "
            "employment is documented."
        ),
    },
    "data_analysis": {
        "value": 2,
        "evidence": (
            "Completed analytics training and multiple Python, SQL, "
            "Power BI, e-commerce, airline, and time-series projects."
        ),
    },
    "sql": {
        "value": 2,
        "evidence": (
            "Working knowledge of joins, aggregation, CTEs, "
            "subqueries, date functions, and BigQuery."
        ),
    },
    "power_bi": {
        "value": 2,
        "evidence": (
            "Built Power BI dashboards using data models, measures, "
            "DAX, slicers, drill-through pages, and KPI cards."
        ),
    },
    "dashboard_tools": {
        "value": 2,
        "evidence": (
            "Experience with Power BI, Looker Studio, Google Sheets, "
            "and Excel reporting."
        ),
    },
    "advanced_power_bi": {
        "value": 1,
        "evidence": (
            "Has portfolio-level Power BI experience but not advanced "
            "professional BI ownership or optimization experience."
        ),
    },
    "dimensional_modeling": {
        "value": 1,
        "evidence": (
            "Has data-modeling fundamentals but no professional "
            "star-schema or semantic-model ownership."
        ),
    },
    "data_cleaning": {
        "value": 2,
        "evidence": (
            "Used Python, pandas, and SQL for cleaning, validation, "
            "missing values, joins, and feature creation."
        ),
    },
    "statistics": {
        "value": 2,
        "evidence": (
            "Completed descriptive statistics and A/B testing work "
            "during analytics training and projects."
        ),
    },
    "python": {
        "value": 2,
        "evidence": (
            "Uses pandas, NumPy, Matplotlib, Seaborn, Plotly, "
            "and Scikit-learn."
        ),
    },
    "customer_operations": {
        "value": 3,
        "evidence": (
            "Professional customer operations experience handling "
            "approximately 350 contacts per week."
        ),
    },
    "customer_contacts": {
        "value": 3,
        "evidence": (
            "Professional experience handling high-volume customer "
            "chat and messaging contacts."
        ),
    },
    "operational_kpis": {
        "value": 3,
        "evidence": (
            "Professionally monitored handling time, response time, "
            "customer satisfaction, volume, and quality scores."
        ),
    },
    "quality_assurance": {
        "value": 3,
        "evidence": (
            "Professional quality score near 99 percent and later "
            "AI content quality assurance experience."
        ),
    },
    "crm_experience": {
        "value": 2,
        "evidence": (
            "Used an internal customer relationship management system."
        ),
    },
    "looker_studio": {
        "value": 2,
        "evidence": (
            "Used Looker Studio in professional customer operations."
        ),
    },
    "jira": {
        "value": 2,
        "evidence": (
            "Used Jira in professional customer operations and "
            "AI quality work."
        ),
    },
    "ai_content_evaluation": {
        "value": 3,
        "evidence": (
            "Professionally reviewed AI outputs, tested prompts, "
            "documented errors, and escalated risky cases."
        ),
    },
    "experimentation_or_text_analysis": {
        "value": 1,
        "evidence": (
            "Designed an A/B testing scenario and has introductory "
            "experience evaluating text-based AI outputs."
        ),
    },
    "customer_or_ecommerce_data": {
        "value": 2,
        "evidence": (
            "Analyzed customer, order, payment, delivery, seller, "
            "and review data in an e-commerce project."
        ),
    },
    "dax_and_data_modeling": {
        "value": 1,
        "evidence": (
            "Has foundational DAX and data-modeling experience from "
            "Power BI projects."
        ),
    },
    "git": {
        "value": 1,
        "evidence": (
            "Uses Git and GitHub for basic version control but needs "
            "more collaborative workflow practice."
        ),
    },
    "machine_learning": {
        "value": 1,
        "evidence": (
            "Understands supervised machine-learning fundamentals "
            "without production deployment experience."
        ),
    },
    "cloud_data_warehouses": {
        "value": 1,
        "evidence": (
            "Has BigQuery experience but limited professional "
            "cloud-platform and data-warehouse experience."
        ),
    },
    "cloud_platforms": {
        "value": 1,
        "evidence": (
            "Has limited cloud experience, mainly through BigQuery."
        ),
    },
    "etl_pipelines": {
        "value": 0,
        "evidence": (
            "No professional automated ETL pipeline experience "
            "is documented."
        ),
    },
    "stakeholder_communication": {
        "value": 3,
        "evidence": (
            "Extensive customer, team-leadership, and non-technical "
            "communication experience."
        ),
    },
    "english": {
        "value": 2,
        "evidence": "Professional working proficiency in English.",
    },
    "attention_to_detail": {
        "value": 3,
        "evidence": (
            "Professional quality assurance and AI output review "
            "required consistent attention to detail."
        ),
    },
}


ROLES = {
    "Business Intelligence Analyst": {
        "source": "bi_analyst_role.txt",
        "required": {
            "professional_analytics_years": 2,
            "advanced_power_bi": 3,
            "sql": 3,
            "dimensional_modeling": 2,
            "stakeholder_communication": 2,
        },
        "preferred": {
            "cloud_platforms": 2,
            "etl_pipelines": 2,
            "cloud_data_warehouses": 2,
            "python": 1,
            "customer_or_ecommerce_data": 1,
        },
    },
    "Customer Insights Analyst": {
        "source": "customer_insights_role.txt",
        "required": {
            "data_analysis": 1,
            "customer_operations": 2,
            "sql": 2,
            "dashboard_tools": 1,
            "operational_kpis": 2,
            "stakeholder_communication": 2,
        },
        "preferred": {
            "python": 1,
            "customer_contacts": 2,
            "crm_experience": 1,
            "looker_studio": 1,
            "power_bi": 1,
            "jira": 1,
            "experimentation_or_text_analysis": 1,
            "ai_content_evaluation": 1,
        },
    },
    "Junior Data Analyst": {
        "source": "data_analyst_role.txt",
        "required": {
            "sql": 2,
            "dashboard_tools": 1,
            "data_cleaning": 2,
            "statistics": 1,
            "english": 2,
            "attention_to_detail": 2,
        },
        "preferred": {
            "python": 1,
            "customer_or_ecommerce_data": 1,
            "dax_and_data_modeling": 1,
            "git": 1,
            "experimentation_or_text_analysis": 1,
            "machine_learning": 1,
            "cloud_data_warehouses": 2,
        },
    },
}


def evaluate_criteria(criteria):
    matched = []
    missing = []

    for skill, minimum_value in criteria.items():
        candidate = CANDIDATE_EVIDENCE[skill]
        candidate_value = candidate["value"]

        result = {
            "skill": skill,
            "candidate_value": candidate_value,
            "minimum_value": minimum_value,
            "evidence": candidate["evidence"],
        }

        if candidate_value >= minimum_value:
            matched.append(result)
        else:
            missing.append(result)

    return matched, missing


def calculate_role_fit(role_name, role):
    matched_required, missing_required = evaluate_criteria(
        role["required"]
    )

    matched_preferred, missing_preferred = evaluate_criteria(
        role["preferred"]
    )

    required_ratio = (
        len(matched_required) / len(role["required"])
    )

    preferred_ratio = (
        len(matched_preferred) / len(role["preferred"])
        if role["preferred"]
        else 1
    )

    score = round(
        (required_ratio * 80)
        + (preferred_ratio * 20),
        1,
    )

    if not missing_required and score >= 85:
        verdict = "STRONG"
    elif len(missing_required) <= 1 and score >= 65:
        verdict = "MODERATE"
    else:
        verdict = "WEAK"

    return {
        "role": role_name,
        "source": role["source"],
        "score": score,
        "verdict": verdict,
        "matched_required": matched_required,
        "missing_required": missing_required,
        "matched_preferred": matched_preferred,
        "missing_preferred": missing_preferred,
    }


def print_criterion_group(title, criteria):
    print(f"\n{title}")

    if not criteria:
        print("- None")
        return

    for criterion in criteria:
        readable_skill = criterion["skill"].replace("_", " ")

        print(
            f"- {readable_skill}: "
            f"{criterion['candidate_value']}/"
            f"{criterion['minimum_value']}"
        )
        print(f"  Evidence: {criterion['evidence']}")


def print_role_result(result):
    print("\n" + "=" * 72)
    print(f"Role: {result['role']}")
    print(f"Source: {result['source']}")
    print(f"Fit score: {result['score']}")
    print(f"Verdict: {result['verdict']}")

    print_criterion_group(
        "Matched required qualifications",
        result["matched_required"],
    )

    print_criterion_group(
        "Missing required qualifications",
        result["missing_required"],
    )

    print_criterion_group(
        "Matched preferred qualifications",
        result["matched_preferred"],
    )

    print_criterion_group(
        "Missing preferred qualifications",
        result["missing_preferred"],
    )


def main():
    results = [
        calculate_role_fit(role_name, role)
        for role_name, role in ROLES.items()
    ]

    results.sort(
        key=lambda result: result["score"],
        reverse=True,
    )

    print("CareerLens deterministic fit analysis")

    for result in results:
        print_role_result(result)

    strongest_match = results[0]

    print("\n" + "=" * 72)
    print("STRONGEST MATCH")
    print(
        f"{strongest_match['role']} "
        f"({strongest_match['score']} - "
        f"{strongest_match['verdict']})"
    )
    print(f"Source: {strongest_match['source']}")


if __name__ == "__main__":
    main()