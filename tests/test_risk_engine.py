
import pytest

from src.risk_engine import (
    calculate_expected_loss,
    calculate_loss_rate,
    calculate_scenarios
)


# ==================================================
# 01. TESTS DE LA PERTE ATTENDUE — 8 TESTS
# ==================================================

@pytest.mark.parametrize(
    "ead,pd,lgd,expected",
    [
        (100000, 5, 45, 2250),
        (200000, 5, 45, 4500),
        (100000, 10, 45, 4500),
        (100000, 5, 60, 3000),
        (100000, 0, 45, 0),
        (100000, 5, 0, 0),
        (1000000, 30, 100, 300000),
        (10000, 5, 45, 225),
    ]
)
def test_expected_loss(ead, pd, lgd, expected):

    assert calculate_expected_loss(
        ead, pd, lgd
    ) == pytest.approx(expected)


# ==================================================
# 02. TESTS DU TAUX DE PERTE — 4 TESTS
# ==================================================

@pytest.mark.parametrize(
    "ead,pd,lgd,expected",
    [
        (100000, 5, 45, 2.25),
        (100000, 10, 45, 4.50),
        (100000, 5, 60, 3.00),
        (100000, 0, 45, 0),
    ]
)
def test_loss_rate(ead, pd, lgd, expected):

    assert calculate_loss_rate(
        ead, pd, lgd
    ) == pytest.approx(expected)


# ==================================================
# 03. TESTS DES SCENARIOS — 4 TESTS
# ==================================================

@pytest.mark.parametrize(
    "scenario,expected",
    [
        ("Favorable", 1125),
        ("Actuel", 2250),
        ("Dégradé", 3375),
        ("Critique", 4500),
    ]
)
def test_risk_scenarios(scenario, expected):

    results = calculate_scenarios(100000, 5, 45)

    assert results[scenario] == pytest.approx(expected)


# ==================================================
# 04. TESTS DES DONNEES INVALIDES — 4 TESTS
# ==================================================

@pytest.mark.parametrize(
    "ead,pd,lgd",
    [
        (-100000, 5, 45),
        (0, 5, 45),
        (100000, -5, 45),
        (100000, 5, 120),
    ]
)
def test_invalid_inputs(ead, pd, lgd):

    with pytest.raises(ValueError):

        calculate_expected_loss(ead, pd, lgd)


# ==================================================
# 05. PLAFONNEMENT DES SCENARIOS — 4 TESTS
# ==================================================

@pytest.mark.parametrize(
    "scenario,expected",
    [
        ("Favorable", 47541.13),
        ("Actuel", 95082.26),
        ("Dégradé", 95082.26),
        ("Critique", 95082.26),
    ]
)
def test_scenario_exposure_limit(scenario, expected):

    results = calculate_scenarios(
        95082.26, 100, 100
    )

    assert results[scenario] == pytest.approx(expected)


# ==================================================
# 06. TESTS DES SCENARIOS A PERTE NULLE — 2 TESTS
# ==================================================

@pytest.mark.parametrize(
    "ead,pd,lgd",
    [
        (100000, 0, 45),
        (100000, 5, 0),
    ]
)
def test_zero_loss_scenarios(ead, pd, lgd):

    results = calculate_scenarios(ead, pd, lgd)

    assert all(
        loss == 0
        for loss in results.values()
    )


# ==================================================
# 07. CONTROLE DES LIMITES DE RISQUE — 2 TESTS
# ==================================================

@pytest.mark.parametrize(
    "ead,pd,lgd",
    [
        (100000, 100, 100),
        (1000000, 80, 90),
    ]
)
def test_scenarios_within_exposure(ead, pd, lgd):

    results = calculate_scenarios(ead, pd, lgd)

    assert all(
        0 <= loss <= ead
        for loss in results.values()
    )


# ==================================================
# 08. COHERENCE DE L'ORDRE DES SCENARIOS — 1 TEST
# ==================================================

def test_scenario_order():

    results = calculate_scenarios(
        100000, 80, 90
    )

    assert (
        results["Favorable"]
        <= results["Actuel"]
        <= results["Dégradé"]
        <= results["Critique"]
    )


# ==================================================
# 09. TAUX DE PERTE MAXIMAL — 1 TEST
# ==================================================

def test_maximum_loss_rate():

    result = calculate_loss_rate(
        95082.26, 100, 100
    )

    assert result == pytest.approx(100)
