from qa_backend import choose_relevant_sources


def test_customer_insights_source_routing():
    sources = choose_relevant_sources(
        "What are Maya's strongest qualifications "
        "for the Customer Insights Analyst role?"
    )

    assert sources == {
        "candidate_profile.txt",
        "customer_insights_role.txt",
    }


def test_data_analyst_interview_source_routing():
    sources = choose_relevant_sources(
        "How should Maya prepare for "
        "the Junior Data Analyst interview?"
    )

    assert sources == {
        "candidate_profile.txt",
        "data_analyst_role.txt",
        "interview_guide.txt",
    }


def test_business_intelligence_source_routing():
    sources = choose_relevant_sources(
        "Is Maya a fit for the Business Intelligence Analyst role?"
    )

    assert sources == {
        "candidate_profile.txt",
        "bi_analyst_role.txt",
    }


def test_skills_roadmap_source_routing():
    sources = choose_relevant_sources(
        "Create a skills roadmap for Maya."
    )

    assert sources == {
        "candidate_profile.txt",
        "skills_roadmap.txt",
    }


def test_general_question_has_no_source_filter():
    sources = choose_relevant_sources(
        "What experience does Maya have?"
    )

    assert sources is None

def test_professional_background_source_routing():
    sources = choose_relevant_sources(
        "Summarize Maya's professional background."
    )

    assert sources == {
        "candidate_profile.txt",
    }