
# ==================================================
# BANKING RISK ANALYTICS
# Moteur de calcul du risque de crédit
# ==================================================

import math


# 01. Validation des paramètres

def validate_inputs(ead, pd, lgd):

    if not all(math.isfinite(x) for x in (ead, pd, lgd)):
        raise ValueError("Les valeurs doivent être finies.")

    if ead <= 0:
        raise ValueError("EAD doit être supérieur à zéro.")

    if not 0 <= pd <= 100:
        raise ValueError("PD doit être compris entre 0 et 100.")

    if not 0 <= lgd <= 100:
        raise ValueError("LGD doit être compris entre 0 et 100.")


# 02. Calcul de la perte attendue

def calculate_expected_loss(ead, pd, lgd):

    validate_inputs(ead, pd, lgd)

    return ead * (pd / 100) * (lgd / 100)


# 03. Calcul du taux de perte

def calculate_loss_rate(ead, pd, lgd):

    expected_loss = calculate_expected_loss(ead, pd, lgd)

    return (expected_loss / ead) * 100


# 04. Simulation des scénarios

def calculate_scenarios(ead, pd, lgd):

    expected_loss = calculate_expected_loss(
        ead, pd, lgd
    )

    return {
        "Favorable": min(ead, expected_loss * 0.5),
        "Actuel": min(ead, expected_loss),
        "Dégradé": min(ead, expected_loss * 1.5),
        "Critique": min(ead, expected_loss * 2)
    }


# ==================================================
# FIN DU CODE
# ==================================================
