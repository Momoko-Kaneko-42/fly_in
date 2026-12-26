install:
	python -m pip install -r requirements.txt

run:
	python main.py $(MAP)

debug:
	python -m pdb main.py $(MAP)

clean:
	find . -type d -name __pycache__ -exec rm -r {} +
	rm -rf .mypy_cache .pytest_cache

lint:
	flake8 .
	mypy . --warn-return-any --warn-unused-ignores --ignore-missing-imports --disallow-untyped-defs --check-untyped-defs

lint-strict:
	flake8 .
	mypy . --strict