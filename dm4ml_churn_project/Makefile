run_all:
	python src/orchestrate.py

ingest:
	python src/ingest_kaggle.py && python src/ingest_hf.py

validate:
	python src/validate_ge.py

transform:
	python src/transform_unify.py

train:
	python src/train.py
