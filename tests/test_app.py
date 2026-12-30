import pandas as pd
import pytest
from dash import html

from src.app.layout import build_context, build_figure, build_indicators, build_layout


@pytest.fixture
def prices():
    """Small price table for the three instruments."""
    return pd.DataFrame(
        {
            "BNP": [100, 105, 110],
            "SG": [50, 52, 56],
            "CAC40": [7000, 7070, 7140],
        },
        index=pd.to_datetime(["2026-01-05", "2026-01-06", "2026-01-07"]),
    )


def test_figure_has_three_curves(prices):
    """Test that the chart shows the three series starting at 100."""
    figure = build_figure(prices)

    assert len(figure.data) == 3
    for trace in figure.data:
        assert trace.y[0] == pytest.approx(100)


def test_indicators_values(prices):
    """Test the performance and the gap shown for BNP."""
    table = build_indicators(prices)
    rows = table.children[1].children
    bnp = [cell.children for cell in rows[0].children]

    assert bnp[:3] == ["BNP Paribas", "+10.00 %", "+8.00 pts"]


def test_benchmark_has_no_gap(prices):
    """Test that the CAC 40 is shown as the reference."""
    table = build_indicators(prices)
    rows = table.children[1].children
    cac = [cell.children for cell in rows[2].children]

    assert cac[2] == "référence"


def test_context_shows_dates(prices):
    """Test that the period and the number of sessions are shown."""
    text = build_context(prices).children

    assert "05/01/2026" in text
    assert "07/01/2026" in text
    assert "3 séances" in text


def test_layout_contains_chart(prices):
    """Test that the page contains the base 100 chart."""
    layout = build_layout(prices)

    assert isinstance(layout, html.Div)
    assert any(
        getattr(child, "id", None) == "base-100-chart" for child in layout.children
    )


def test_indicators_show_risk():
    """Test the volatility and the maximum drawdown shown for BNP."""
    prices = pd.DataFrame(
        {
            "BNP": [100, 120, 90, 130],
            "SG": [50, 52, 51, 53],
            "CAC40": [7000, 7070, 7040, 7100],
        },
        index=pd.to_datetime(["2026-01-05", "2026-01-06", "2026-01-07", "2026-01-08"]),
    )

    table = build_indicators(prices)
    bnp = [cell.children for cell in table.children[1].children[0].children]

    assert bnp[4] == "-25.0 %"
    assert bnp[3].endswith(" %")


def test_risk_unavailable_with_two_prices(prices):
    table = build_indicators(prices.iloc[:2])
    bnp = [cell.children for cell in table.children[1].children[0].children]

    assert bnp[3:] == ["N/D", "N/D"]
