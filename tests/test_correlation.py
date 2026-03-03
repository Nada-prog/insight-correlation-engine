import pytest
import pandas as pd

from correlation.correlation import correlate_low_engagement
from data.mock_data import generate_mock_vision, generate_mock_nlp


def test_valid_correlation():
    vision = generate_mock_vision()
    nlp = generate_mock_nlp()

    result = correlate_low_engagement(vision, nlp)

    assert not result.empty
    assert "topic" in result.columns
    assert all(result["engagement_level"] == "Low")


def test_empty_input():
    with pytest.raises(ValueError):
        correlate_low_engagement(pd.DataFrame(), pd.DataFrame())


def test_no_low_engagement():
    vision = generate_mock_vision()
    vision["engagement_level"] = "High"

    nlp = generate_mock_nlp()

    result = correlate_low_engagement(vision, nlp)

    assert result.empty


def test_missing_columns():
    vision = pd.DataFrame({"wrong": [1]})
    nlp = pd.DataFrame({"wrong": [1]})

    with pytest.raises(ValueError):
        correlate_low_engagement(vision, nlp)