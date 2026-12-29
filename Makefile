
# ==================================================
# BANKING RISK ANALYTICS V3
# Professional Makefile
# Data Management | Risk Analytics | Dataiku DSS
# ==================================================

# ==================================================
# 01. CONFIGURATION
# ==================================================

PYTHON := .venv/bin/python
BACKUP := backups/webapp/banking_risk_simulator_v3.py
DSS_URL := http://127.0.0.1:11200/
LOG_DIR := logs
TEST_DIR := tests/

.DEFAULT_GOAL := help

.PHONY: help install environment diagnostic data quality \
        syntax backup test report validate

# ==================================================
# 02. HELP
# ==================================================

help:
	@echo "========================================"
	@echo "BANKING RISK ANALYTICS V3"
	@echo "========================================"
	@echo "make install     : Installer les dependances"
	@echo "make environment : Verifier Python"
	@echo "make diagnostic  : Verifier Python et Dataiku"
	@echo "make data        : Generer les donnees"
	@echo "make quality     : Controler les donnees"
	@echo "make syntax      : Verifier la syntaxe Python"
	@echo "make backup      : Verifier la sauvegarde Webapp"
	@echo "make test        : Executer tous les tests"
	@echo "make report      : Generer les rapports de tests"
	@echo "make validate    : Validation complete"
	@echo "========================================"

# ==================================================
# 03. INSTALLATION DES DEPENDANCES
# ==================================================

install:
	@echo "===== INSTALLATION DES DEPENDANCES ====="
	$(PYTHON) -m pip install -r requirements.txt
	$(PYTHON) -m pip check
	@echo "INSTALLATION : SUCCESS"

# ==================================================
# 04. ENVIRONNEMENT PYTHON
# ==================================================

environment:
	@echo "===== ENVIRONNEMENT PYTHON ====="
	test -x $(PYTHON)
	$(PYTHON) --version
	$(PYTHON) -m pip --version
	$(PYTHON) -m pip check
	$(PYTHON) -m pytest --version
	@echo "ENVIRONNEMENT : SUCCESS"

# ==================================================
# 05. DIAGNOSTIC TECHNIQUE
# ==================================================

diagnostic: environment
	@echo "===== DATAIKU DSS ====="
	curl -fsS --max-time 10 -o /dev/null \
	-w "HTTP : %{http_code}\n" $(DSS_URL)
	@echo "DIAGNOSTIC : SUCCESS"

# ==================================================
# 06. GENERATION DES DONNEES
# ==================================================

data:
	@echo "===== GENERATION DES DONNEES ====="
	$(PYTHON) scripts/generate_data.py
	@echo "GENERATION : SUCCESS"

# ==================================================
# 07. CONTROLE QUALITE DES DONNEES
# ==================================================

quality:
	@echo "===== CONTROLE QUALITE ====="
	$(PYTHON) scripts/check_quality.py
	@echo "EXECUTION CONTROLE QUALITE : SUCCESS"

# ==================================================
# 08. VERIFICATION SYNTAXIQUE
# ==================================================

syntax:
	@echo "===== SYNTAXE PYTHON ====="
	$(PYTHON) -m py_compile src/risk_engine.py
	$(PYTHON) -m py_compile tests/test_risk_engine.py
	$(PYTHON) -m py_compile scripts/generate_data.py
	$(PYTHON) -m py_compile scripts/check_quality.py
	$(PYTHON) -m py_compile $(BACKUP)
	@echo "SYNTAXE : SUCCESS"

# ==================================================
# 09. VERIFICATION DE LA SAUVEGARDE WEBAPP
# ==================================================

backup:
	@echo "===== SAUVEGARDE WEBAPP ====="
	test -s $(BACKUP)
	ls -lh $(BACKUP)
	wc -l $(BACKUP)
	$(PYTHON) -m py_compile $(BACKUP)
	@echo "===== VERIFICATION DU LAYOUT ====="
	grep -n 'app.layout' $(BACKUP)
	@echo "===== VERIFICATION DES CALLBACKS ====="
	grep -n '@app.callback' $(BACKUP)
	@echo "===== VERIFICATION DU MOTEUR DE RISQUE ====="
	grep -n 'from risk_engine import' $(BACKUP)
	@echo "BACKUP : SUCCESS"

# ==================================================
# 10. TESTS AUTOMATISES
# ==================================================

test:
	@echo "===== TESTS AUTOMATIQUES ====="
	$(PYTHON) -m pytest $(TEST_DIR) -v
	@echo "TESTS : SUCCESS"

# ==================================================
# 11. RAPPORTS DE TESTS
# ==================================================

report:
	@echo "===== RAPPORTS DE TESTS ====="
	mkdir -p $(LOG_DIR)
	@status=0; \
	$(PYTHON) -m pytest $(TEST_DIR) -v \
	--junitxml=$(LOG_DIR)/test_report.xml \
	> $(LOG_DIR)/test_report.txt 2>&1 || status=$$?; \
	cat $(LOG_DIR)/test_report.txt; \
	exit $$status
	ls -lh $(LOG_DIR)/test_report.*
	@echo "REPORT : SUCCESS"

# ==================================================
# 12. VALIDATION COMPLETE DU PROJET
# ==================================================

validate:
	@echo "========================================"
	@echo "BANKING RISK ANALYTICS V3"
	@echo "VALIDATION COMPLETE"
	@echo "========================================"
	@$(MAKE) diagnostic
	@$(MAKE) syntax
	@$(MAKE) quality
	@$(MAKE) backup
	@$(MAKE) report
	@echo "========================================"
	@echo "VALIDATION : SUCCESS"
	@echo "BANKING RISK ANALYTICS V3"
	@echo "========================================"
