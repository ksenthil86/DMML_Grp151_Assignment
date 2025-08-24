# Data Versioning Strategy with DVC

## 1. Initialize DVC in the Project
```sh
dvc init
git commit -m "Initialize DVC for data versioning"
```

## 2. Track Raw Datasets
For each new or updated dataset in `data/raw`, run:
```sh
dvc add data/raw/<dataset_name>.csv
git add data/raw/<dataset_name>.csv.dvc .gitignore
git commit -m "Track <dataset_name>.csv with DVC"
```

## 3. Push Data to Remote Storage
Set up a DVC remote (if not done already):
```sh
dvc remote add -d storage <remote_url>
```
Push data and metadata:
```sh
dvc push
git push
```

## 4. Version Metadata
Maintain a changelog for each dataset version in a file like `data/raw/CHANGELOG.md`:
```markdown
## web_logs.csv
- 2025-08-22: Initial ingestion
- 2025-08-24: Added new records from August
```

## 5. Workflow for New Data
- Place new data in `data/raw/`
- Run `dvc add` and commit changes
- Update changelog
- Push with `dvc push` and `git push`

## 6. Reproducibility
To retrieve a specific version:
```sh
git checkout <commit_hash>
dvc pull
```

---

**Summary:**  
All datasets in `data/raw` are tracked with DVC. Each change is committed to Git and pushed to remote storage,