PYTHON ?= python3

.PHONY: install generate verify

install:
	$(PYTHON) -m pip install -r requirements-dev.txt

generate:
	$(PYTHON) scripts/marketplace.py --write

verify:
	$(PYTHON) scripts/marketplace.py
