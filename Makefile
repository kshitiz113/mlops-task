.PHONY: install run test lint docker-build docker-run

install:
	pip install -r requirements.txt

run:
	python run.py --input data.csv --config config.yaml --output metrics.json --log-file run.log

test:
	PYTHONPATH=. pytest

lint:
	flake8 .

docker-build:
	docker build -t mlops-task .

docker-run:
	docker run --rm mlops-task