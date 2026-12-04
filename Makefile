.PHONY: data train validate experiments site all test clean

PYTHON ?= python3

data:
	$(PYTHON) scripts/download_data.py
	$(PYTHON) -m src.data.pipeline

train:
	$(PYTHON) -m src.models.train_all

validate:
	$(PYTHON) -m src.validation.run_validation

experiments:
	$(PYTHON) -m src.experiments.run_all

site:
	mkdocs build

all: data train validate experiments site

test:
	pytest tests/ -v

clean:
	rm -rf data/processed results/ figures/ site/
