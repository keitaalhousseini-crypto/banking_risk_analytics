# =====================================================
# BANKING RISK SIMULATOR V3
# Dataiku DSS - Customer Credit Risk Analytics
# =====================================================
# 01. IMPORTATIONS
import dataiku
import pandas as pd
from dash import html, dcc, Input, Output
import plotly.graph_objects as go
from risk_engine import (
    calculate_expected_loss,
    calculate_loss_rate,
    calculate_scenarios
)
# 02. CONFIGURATION
COLORS = {
    "primary": "#10243D",
    "blue": "#2563EB",
    "green": "#16A34A",
    "orange": "#D97706",
    "red": "#DC2626",
    "background": "#F4F7FB",
    "white": "#FFFFFF"
}
RISK_COLORS = {
    "LOW": COLORS["green"],
    "MEDIUM": COLORS["blue"],
    "HIGH": COLORS["orange"],
    "CRITICAL": COLORS["red"]
}
CARD_STYLE = {
    "backgroundColor": COLORS["white"],
    "padding": "20px",
    "borderRadius": "12px",
    "marginBottom": "20px",
    "boxShadow": "0 2px 8px rgba(0,0,0,0.08)"
}
PD_MAPPING = {
    "LOW": 1.0,
    "MEDIUM": 5.0,
    "HIGH": 15.0,
    "CRITICAL": 30.0
}
# 03. CHARGEMENT DU DATASET DATAIKU
dataset = dataiku.Dataset(
    "bank_customers_kpi_ready"
)
portfolio = dataset.get_dataframe()
portfolio["ead"] = portfolio["outstanding_debt"]
portfolio["pd"] = (
    portfolio["risk_category"].map(PD_MAPPING)
)
portfolio["lgd"] = 45.0
# 04. CONTROLES QUALITE
assert not portfolio.empty
assert portfolio["customer_id"].notna().all()
assert portfolio["customer_id"].is_unique
assert portfolio["pd"].notna().all()
assert (portfolio["ead"] > 0).all()
assert portfolio["quality_status"].eq("VALID").all()
portfolio = portfolio.set_index(
    "customer_id",
    drop=False
).sort_index()
# 05. CALCUL DES KPI DU PORTEFEUILLE
portfolio["expected_loss"] = portfolio.apply(
    lambda row: calculate_expected_loss(
        row["ead"],
        row["pd"],
        row["lgd"]
    ),
    axis=1
)
TOTAL_CUSTOMERS = len(portfolio)
TOTAL_EAD = portfolio["ead"].sum()
TOTAL_EL = portfolio["expected_loss"].sum()
TOTAL_LOSS_RATE = TOTAL_EL / TOTAL_EAD * 100
HIGH_RISK_CUSTOMERS = portfolio[
    "risk_category"
].isin(["HIGH", "CRITICAL"]).sum()
# 06. FONCTIONS UTILITAIRES
def format_euro(value):
    return (
        f"{value:,.2f}"
        .replace(",", " ")
        .replace(".", ",")
        + " €"
    )
def format_percent(value):
    return f"{value:.2f}".replace(".", ",") + " %"
def kpi_card(title, value, color):
    return html.Div(
        [
            html.H4(title),
            html.H2(
                value,
                style={"color": color}
            )
        ],
        style={
            **CARD_STYLE,
            "borderLeft": f"5px solid {color}",
            "flex": "1",
            "minWidth": "180px"
        }
    )
# 07. OPTIONS DU MENU CLIENT
CUSTOMER_OPTIONS = [
    {
        "label": (
            f"{row.customer_id}"
            f" — {row.risk_category}"
        ),
        "value": row.customer_id
    }
    for row in portfolio.itertuples(index=False)
]
DEFAULT_CUSTOMER = CUSTOMER_OPTIONS[0]["value"]
# 08. INTERFACE GRAPHIQUE
app.layout = html.Div(
    [
        # EN-TETE
        html.Div(
            [
                html.H1("BANKING RISK SIMULATOR V3"),
                html.P(
                    "Credit Risk Analytics | Dataiku DSS"
                ),
                html.P(
                    "Simulation interactive du risque client"
                )
            ],
            style={
                "backgroundColor": COLORS["primary"],
                "color": "white",
                "padding": "25px",
                "borderRadius": "12px",
                "marginBottom": "20px"
            }
        ),
        # KPI GLOBAUX
        html.H2("01. Portefeuille bancaire"),
        html.P(
            "Indicateurs de référence — LGD fixée à 45 %"
        ),
        html.Div(
            [
                kpi_card(
                    "CLIENTS",
                    str(TOTAL_CUSTOMERS),
                    COLORS["blue"]
                ),
                kpi_card(
                    "EXPOSITION TOTALE",
                    format_euro(TOTAL_EAD),
                    COLORS["primary"]
                ),
                kpi_card(
                    "EXPECTED LOSS",
                    format_euro(TOTAL_EL),
                    COLORS["orange"]
                ),
                kpi_card(
                    "LOSS RATE",
                    format_percent(TOTAL_LOSS_RATE),
                    COLORS["red"]
                ),
                kpi_card(
                    "HIGH / CRITICAL",
                    str(HIGH_RISK_CUSTOMERS),
                    COLORS["red"]
                )
            ],
            style={
                "display": "flex",
                "gap": "15px",
                "flexWrap": "wrap"
            }
        ),
        # SELECTION CLIENT
        html.Div(
            [
                html.H2("02. Sélection du client"),
                dcc.Dropdown(
                    id="customer-selector",
                    options=CUSTOMER_OPTIONS,
                    value=DEFAULT_CUSTOMER,
                    clearable=False,
                    searchable=True
                ),
                html.Br(),
                html.Div(id="customer-profile")
            ],
            style=CARD_STYLE
        ),
        # PARAMETRES DE SIMULATION
        html.Div(
            [
                html.H2("03. Paramètres de simulation"),
                html.H4("Probabilité de défaut (PD %)"),
                dcc.Slider(
                    id="pd-slider",
                    min=0,
                    max=100,
                    step=0.5,
                    value=float(
                        portfolio.loc[
                            DEFAULT_CUSTOMER, "pd"
                        ]
                    ),
                    marks={
                        0: "0 %",
                        25: "25 %",
                        50: "50 %",
                        75: "75 %",
                        100: "100 %"
                    },
                    tooltip={
                        "always_visible": True
                    }
                ),
                html.Br(),
                html.H4("Perte en cas de défaut (LGD %)"),
                dcc.Slider(
                    id="lgd-slider",
                    min=0,
                    max=100,
                    step=5,
                    value=45,
                    marks={
                        0: "0 %",
                        25: "25 %",
                        50: "50 %",
                        75: "75 %",
                        100: "100 %"
                    },
                    tooltip={
                        "always_visible": True
                    }
                )
            ],
            style=CARD_STYLE
        ),
        # KPI INDIVIDUELS
        html.H2("04. Indicateurs de risque client"),
        html.Div(
            id="customer-risk-kpis",
            style={
                "display": "flex",
                "gap": "20px",
                "flexWrap": "wrap"
            }
        ),
        # GRAPHIQUE DES SCENARIOS
        html.Div(
            [
                html.H2("05. Analyse des scénarios"),
                dcc.Graph(
                    id="risk-scenario-chart"
                ),
                html.P(
                    "Coefficients pédagogiques : "
                    "0,5 ; 1 ; 1,5 et 2."
                )
            ],
            style=CARD_STYLE
        ),
        # METHODOLOGIE
        html.Div(
            [
                html.H2("06. Méthodologie"),
                html.H3("EL = EAD × PD × LGD"),
                html.P(
                    "EAD : approximation par la dette restante."
                ),
                html.P(
                    "PD : hypothèse associée à la catégorie "
                    "de risque, modifiable manuellement."
                ),
                html.P(
                    "LGD : hypothèse initiale de 45 %."
                ),
                html.P(
                    "Calculs centralisés dans risk_engine.py."
                )
            ],
            style=CARD_STYLE
        ),
        html.Div(
            "Simulation pédagogique — Données simulées. "
            "Ne constitue pas un modèle bancaire "
            "réglementaire validé.",
            style={
                "backgroundColor": "#FFF7ED",
                "color": "#92400E",
                "padding": "15px",
                "borderRadius": "8px"
            }
        )
    ],
    style={
        "backgroundColor": COLORS["background"],
        "padding": "25px",
        "fontFamily": "Arial, sans-serif",
        "maxWidth": "1400px",
        "margin": "auto"
    }
)
# 09. CALLBACK : SELECTION DU CLIENT
@app.callback(
    Output("customer-profile", "children"),
    Output("pd-slider", "value"),
    Input("customer-selector", "value")
)
def update_customer(customer_id):
    customer = portfolio.loc[customer_id]
    profile = html.Div(
        [
            kpi_card(
                "REVENU MENSUEL",
                format_euro(customer["monthly_income"]),
                COLORS["blue"]
            ),
            kpi_card(
                "DETTE RESTANTE",
                format_euro(customer["ead"]),
                COLORS["orange"]
            ),
            kpi_card(
                "EPARGNE",
                format_euro(customer["savings_balance"]),
                COLORS["green"]
            ),
            kpi_card(
                "SCORE DE RISQUE",
                str(customer["total_risk_score"]),
                COLORS["primary"]
            ),
            kpi_card(
                "CATEGORIE",
                customer["risk_category"],
                RISK_COLORS[customer["risk_category"]]
            )
        ],
        style={
            "display": "flex",
            "gap": "15px",
            "flexWrap": "wrap"
        }
    )
    return profile, float(customer["pd"])
# 10. CALLBACK : SIMULATION DU RISQUE
@app.callback(
    Output("customer-risk-kpis", "children"),
    Output("risk-scenario-chart", "figure"),
    Input("customer-selector", "value"),
    Input("pd-slider", "value"),
    Input("lgd-slider", "value")
)
def update_simulation(customer_id, pd_value, lgd):
    customer = portfolio.loc[customer_id]
    ead = float(customer["ead"])
    expected_loss = calculate_expected_loss(
        ead, pd_value, lgd
    )
    loss_rate = calculate_loss_rate(
        ead, pd_value, lgd
    )
    scenarios = calculate_scenarios(
        ead, pd_value, lgd
    )
    kpis = [
        kpi_card(
            "EXPECTED LOSS",
            format_euro(expected_loss),
            COLORS["orange"]
        ),
        kpi_card(
            "LOSS RATE",
            format_percent(loss_rate),
            COLORS["blue"]
        )
    ]
    names = list(scenarios.keys())
    losses = list(scenarios.values())
    fig = go.Figure(
        go.Bar(
            x=names,
            y=losses,
            marker_color=[
                COLORS["green"],
                COLORS["blue"],
                COLORS["orange"],
                COLORS["red"]
            ],
            text=[
                format_euro(value)
                for value in losses
            ],
            textposition="auto"
        )
    )
    fig.update_layout(
        title="Simulation des scénarios de risque",
        template="plotly_white",
        xaxis_title="Scénarios",
        yaxis_title="Perte attendue (€)",
        height=400,
        showlegend=False,
        yaxis={
            "range": [
                0,
                max(1, max(losses) * 1.2)
            ]
        }
    )
    if expected_loss == 0:
        fig.add_annotation(
            text="Perte attendue nulle",
            xref="paper",
            yref="paper",
            x=0.5,
            y=0.5,
            showarrow=False
        )
    return kpis, fig
