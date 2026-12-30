import pandas as pd
import plotly.graph_objects as go
from dash import dcc, html

from src.analytics.benchmark import calculate_relative_performance
from src.analytics.performance import calculate_base_100, calculate_cumulative_returns
from src.analytics.risk import calculate_risk_metrics

BENCHMARK = "CAC40"

PERIODS = {
    "3 mois": 3,
    "6 mois": 6,
    "1 an": 12,
}

NAMES = {
    "BNP": "BNP Paribas",
    "SG": "Société Générale",
    "CAC40": "CAC 40",
}


def build_figure(prices: pd.DataFrame) -> go.Figure:
    """Draw the three series in base 100 on one chart."""
    base_100 = calculate_base_100(prices)

    figure = go.Figure()
    for column in base_100.columns:
        figure.add_trace(
            go.Scatter(
                x=base_100.index,
                y=base_100[column],
                mode="lines",
                name=NAMES.get(column, column),
            )
        )

    figure.update_layout(
        title="Évolution en base 100",
        xaxis_title="Date",
        yaxis_title="Base 100",
        hovermode="x unified",
    )
    return figure


def build_indicators(prices: pd.DataFrame) -> html.Table:
    """Show performance and risk indicators."""
    cumulative = calculate_cumulative_returns(prices)
    relative = calculate_relative_performance(cumulative, BENCHMARK)
    risk = calculate_risk_metrics(prices)[0] if len(prices) >= 3 else None

    rows = []
    for column in prices.columns:
        performance = cumulative[column].iloc[-1] * 100

        if column == BENCHMARK:
            gap = "référence"
        else:
            gap = f"{relative[column].iloc[-1] * 100:+.2f} pts"

        volatility = "N/D"
        drawdown = "N/D"

        if risk is not None:
            volatility = f"{risk.loc[column, 'annualized_volatility'] * 100:.1f} %"
            drawdown = f"{risk.loc[column, 'max_drawdown'] * 100:.1f} %"

        rows.append(
            html.Tr(
                [
                    html.Td(NAMES.get(column, column)),
                    html.Td(f"{performance:+.2f} %"),
                    html.Td(gap),
                    html.Td(volatility),
                    html.Td(drawdown),
                ]
            )
        )

    header = html.Tr(
        [
            html.Th("Instrument"),
            html.Th("Performance"),
            html.Th("Écart avec le CAC 40"),
            html.Th("Volatilité annualisée"),
            html.Th("Baisse maximale"),
        ]
    )

    return html.Table([html.Thead(header), html.Tbody(rows)])


def build_context(prices: pd.DataFrame) -> html.P:
    """Give the period, the frequency and the source of the data."""
    start = prices.index[0].strftime("%d/%m/%Y")
    end = prices.index[-1].strftime("%d/%m/%Y")
    return html.P(
        f"Du {start} au {end} · données quotidiennes · {len(prices)} séances · "
        "source : Yahoo Finance · prix de clôture hors dividendes"
    )


def build_error_message(message: str) -> html.P:
    """Show a readable message instead of the results."""
    return html.P(message, style={"color": "#b00020", "fontWeight": "bold"})


def build_error_layout(message: str) -> html.Div:
    """Page shown when the data cannot be loaded at all."""
    return html.Div(
        [
            html.H1("MarketPulse"),
            build_error_message(message),
            html.P("Vérifiez votre connexion internet, puis relancez l'application."),
        ]
    )


def build_layout(prices: pd.DataFrame) -> html.Div:
    """Assemble the dashboard page."""
    return html.Div(
        [
            html.H1("MarketPulse"),
            html.H2("BNP Paribas et Société Générale face au CAC 40"),
            html.Label("Période d'analyse"),
            dcc.RadioItems(
                id="period-selector",
                options=list(PERIODS),
                value="1 an",
                inline=True,
            ),
            html.Div(id="context", children=build_context(prices)),
            html.Div(id="indicators", children=build_indicators(prices)),
            dcc.Graph(id="base-100-chart", figure=build_figure(prices)),
        ]
    )
