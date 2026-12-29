
# Banking Risk Analytics V3

## Credit Risk Analytics & Interactive Banking Risk Simulator

An educational end-to-end banking data analytics project combining
Dataiku DSS, Python, Pandas, Dash, Plotly, automated data quality
controls, software testing and continuous integration.

## 1. Business Context

Financial institutions need reliable data and analytical tools
to monitor credit exposure, identify high-risk customers and
estimate potential credit losses.

This project demonstrates how data analytics can support
credit risk monitoring and scenario analysis using synthetic
banking customer data.

## 2. Business Objectives

- Assess banking customer risk profiles.
- Detect and isolate data quality anomalies.
- Monitor total credit exposure.
- Calculate expected credit losses.
- Identify high-risk and critical-risk customers.
- Simulate changes in probability of default.
- Simulate changes in loss given default.
- Compare multiple credit risk scenarios.
- Automate technical validation and testing.

## 3. Technology Stack

| Technology | Purpose |
|---|---|
| Dataiku DSS | Data preparation and analytics |
| Python | Credit risk calculation engine |
| Pandas | Data manipulation and aggregation |
| Dash | Interactive web application |
| Plotly | Interactive data visualization |
| Pytest | Automated unit testing |
| Makefile | Local workflow automation |
| Git | Version control |
| GitHub Actions | Continuous integration configuration |
| VS Code | Development environment |

## 4. Project Architecture

```text
Synthetic CSV Data
        |
        v
Dataiku DSS Flow
        |
        v
Data Preparation & Quality Controls
        |
        v
Validated Banking Dataset
        |
        v
Python Credit Risk Engine
        |
        v
Dash & Plotly Interactive Webapp

Supporting validation:
Pytest -> Makefile -> GitHub Actions
```

## 5. Data Quality Results

The project uses 500 synthetic banking customer records.

| Indicator | Result |
|---|---:|
| Raw records | 500 |
| Columns | 10 |
| Distinct customer identifiers | 495 |
| Duplicate records | 5 |
| Valid records | 460 |
| Rejected records | 40 |
| Data quality rate | 92.00% |

Data quality controls are applied before customer records
are used for portfolio analytics.

## 6. Portfolio Analytics

The following results were observed in the local Dataiku
application using the simulated dataset.

| Banking KPI | Result |
|---|---:|
| Valid customers | 460 |
| Total credit exposure | EUR 51,873,449.64 |
| Expected loss | EUR 1,682,000.63 |
| Expected loss rate | 3.24% |
| High and critical risk customers | 117 |
| High and critical risk customer share | 25.43% |

These figures represent simulated portfolio results,
not actual banking customer information.

## 7. Credit Risk Methodology

The expected loss calculation is based on:

EL = EAD x PD x LGD

Where:

- EAD: Exposure at Default.
- PD: Probability of Default.
- LGD: Loss Given Default.
- EL: Expected Loss.

Outstanding debt is used as an approximation of EAD.

The initial probability of default is assigned using
educational risk category assumptions.

| Risk Category | Assumed PD |
|---|---:|
| LOW | 1% |
| MEDIUM | 5% |
| HIGH | 15% |
| CRITICAL | 30% |

The default LGD assumption is 45%.

### Calculation Example

For a customer with:

- EAD: EUR 100,000
- PD: 5%
- LGD: 45%

Expected Loss:

100,000 x 0.05 x 0.45 = EUR 2,250

Expected Loss Rate:

2,250 / 100,000 x 100 = 2.25%

## 8. Interactive Risk Simulator

The Dataiku Dash Webapp allows users to:

- Select a banking customer.
- Display the customer financial profile.
- Review the assigned risk category.
- Adjust PD from 0% to 100%.
- Adjust LGD from 0% to 100%.
- Recalculate expected loss dynamically.
- Compare four educational risk scenarios.

| Scenario | Expected Loss Multiplier |
|---|---:|
| Favorable | 0.5 |
| Current | 1.0 |
| Deteriorated | 1.5 |
| Critical | 2.0 |

Scenario losses are capped at the exposure amount
within this simplified educational model.

## 9. Automated Testing

The Python risk engine is covered by 30 automated tests.

Test categories include:

- Expected loss calculations.
- Expected loss rate calculations.
- Scenario calculations.
- Invalid input validation.
- Zero-loss scenarios.
- Maximum exposure limits.
- Scenario ordering.
- Maximum loss rate.

Latest local validation:

```text
30 passed
VALIDATION : SUCCESS
```

## 10. Repository Structure

```text
banking_risk_analytics/
├── .github/
│   └── workflows/
│       └── ci.yml
├── backups/
├── data/
│   └── raw/
│       └── bank_customers.csv
├── docs/
├── images/
├── scripts/
│   ├── generate_data.py
│   └── check_quality.py
├── src/
│   ├── __init__.py
│   └── risk_engine.py
├── tests/
│   ├── __init__.py
│   └── test_risk_engine.py
├── webapp/
│   └── banking_risk_simulator_v3.py
├── risk_engine.py
├── Makefile
├── requirements.txt
├── .gitignore
└── README.md
```

The reference risk engine is maintained in
`src/risk_engine.py`.

## 11. Local Installation and Testing

Python 3.13.9 was used for local validation.

Create a Python virtual environment:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

Install testing dependencies:

```bash
python -m pip install -r requirements.txt
```

Run the automated tests:

```bash
python -m pytest tests/ -v
```

Run data quality controls:

```bash
python scripts/check_quality.py
```

## 12. Makefile Automation

| Command | Description |
|---|---|
| make help | Display available commands |
| make install | Install dependencies |
| make environment | Validate Python environment |
| make diagnostic | Check Python and Dataiku |
| make data | Generate synthetic data |
| make quality | Execute data quality controls |
| make syntax | Validate Python syntax |
| make backup | Validate Webapp backup |
| make test | Execute automated tests |
| make report | Generate test reports |
| make validate | Execute full local validation |

Full local validation requires a running Dataiku DSS
instance accessible at http://127.0.0.1:11200/.

## 13. Dataiku Deployment Requirements

The Webapp was developed and tested in a local
Dataiku DSS environment.

Recreating the application requires:

1. A compatible Dataiku DSS installation.
2. Importing the synthetic banking dataset.
3. Recreating the data preparation and quality flow.
4. Creating the bank_customers_kpi_ready dataset.
5. Installing the risk engine in the project library.
6. Configuring a compatible Dash Webapp environment.
7. Importing the Webapp Python source code.

The repository includes Python source code but is not
a complete standalone Dataiku project deployment package.

## 14. Continuous Integration

A GitHub Actions workflow is configured to:

- Install Python dependencies.
- Validate Python syntax.
- Execute automated tests.
- Generate XML test reports.
- Upload test artifacts.

Python 3.12 and 3.13 are configured in the CI matrix.

Local tests have passed successfully.
Cloud CI execution remains to be verified after publication.

## 15. Dashboard Screenshots


## 15. Illustrative Project Visuals

> These AI-generated mockups illustrate the project concept.
> They are not authentic Dataiku screenshots.
> Additional features and figures are illustrative and unverified.

### 15.1 Dataiku Flow

![Dataiku Flow](images/01_dataiku_flow.png)

### 15.2 Data Quality

![Data Quality](images/02_data_quality.png)

### 15.3 Portfolio Dashboard

![Portfolio Dashboard](images/03_portfolio_dashboard.png)

### 15.4 Customer Financial Profile

![Customer Profile](images/04_customer_profile.png)

### 15.5 Risk Scenario Simulation

![Risk Simulation](images/05_risk_simulation.png)

### 15.6 Automated Testing

![Automated Tests](images/06_automated_tests.png)

## 16. Skills Demonstrated

- Banking Data Analytics
- Credit Risk Analytics
- Data Management
- Data Quality Management
- Data Preparation
- Business Intelligence
- Python Programming
- Interactive Dashboard Development
- Automated Software Testing
- Workflow Automation
- Continuous Integration

## 17. Limitations and Disclaimer

This project is intended for educational and portfolio
purposes only.

All banking customer data is synthetic.

PD and LGD assumptions are illustrative and have not
been statistically calibrated against historical defaults.

This project is not a validated IFRS 9, Basel regulatory
capital or production credit risk model.

It must not be used to make real lending decisions.

## 18. Future Improvements

- Historical default probability estimation.
- Machine learning credit risk classification.
- Model performance monitoring.
- Explainable AI for credit risk.
- Database integration.
- Automated Dataiku project deployment.
- Additional integration and application tests.

## Author

Alhousseini Keita

Data Management | Data Analytics | Banking Risk Analytics

Portfolio project developed with Dataiku DSS and Python.
