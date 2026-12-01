.PHONY: data train validate experiments site all test clean

data:
	python scripts/download_data.py
	python -m src.data.pipeline

train:
	python -m src.models.train_all

validate:
	python -m src.validation.run_validation

experiments:
	python -m src.experiments.run_all

site:
	mkdocs build

all: data train validate experiments site

test:
	pytest tests/ -v

clean:
	rm -rf data/processed results/ figures/ site/
