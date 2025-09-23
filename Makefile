.PHONY: setup train eval serve test lint type fmt

setup:
	python -m pip install -U pip
	pip install -e .[dev]

train:
	python scripts/simulate_data.py
	python -m src.diab_triage.train --config config/config.yaml

eval:
	python -m src.diab_triage.evaluate --config config/config.yaml

serve:
	python -m src.diab_triage.service --config config/config.yaml

fmt:
	black .

lint:
	ruff check .

type:
	mypy .

test:
	pytest -q 