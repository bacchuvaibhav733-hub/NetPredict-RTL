.PHONY: install generate train evaluate pipeline test lint clean help

PYTHON ?= python3

help:
	@echo "NetPredict-RTL Makefile"
	@echo "  install   : Install package and dependencies"
	@echo "  generate  : Generate synthetic netlists"
	@echo "  train     : Train XGBoost models"
	@echo "  evaluate  : Evaluate results and generate plots"
	@echo "  pipeline  : Run full end-to-end pipeline"
	@echo "  test      : Run pytest suite"
	@echo "  lint      : Check code style with flake8/black"

install:
	pip install -r requirements.txt

generate:
	$(PYTHON) src/dataset_generator.py

train:
	$(PYTHON) src/train.py

evaluate:
	$(PYTHON) src/evaluate.py

pipeline:
	$(PYTHON) src/run_pipeline.py

test:
	pytest tests/

lint:
	flake8 src/ tests/
	black --check src/ tests/

clean:
	rm -rf data/raw/*.csv data/processed/*.csv
	rm -rf results/figures/*.png results/reports/*.csv
	rm -rf models/*.pkl
	find . -type d -name __pycache__ -exec rm -rf {} +
