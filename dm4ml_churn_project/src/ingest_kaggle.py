import zipfile, shutil
from pathlib import Path
from kaggle.api.kaggle_api_extended import KaggleApi
from common import load_config, ts_dir, setup_logger, ensure_dirs

def main():
    cfg = load_config()
    logger = setup_logger("ingest_kaggle", cfg["paths"]["logs_dir"])
    raw_root = Path(cfg["paths"]["raw_kaggle_root"])
    ensure_dirs(raw_root)

    out_dir = ts_dir(raw_root)
    dataset = cfg["kaggle"]["dataset"]
    logger.info(f"Downloading Kaggle dataset: {dataset} -> {out_dir}")

    api = KaggleApi(); api.authenticate()
    api.dataset_download_files(dataset, path=str(out_dir), quiet=False)

    # unzip
    for z in out_dir.glob("*.zip"):
        with zipfile.ZipFile(z, "r") as f:
            f.extractall(out_dir)
        z.unlink()

    # normalize filename if necessary
    pattern = cfg["kaggle"]["expected_csv_glob"]
    csvs = list(out_dir.glob(pattern))
    if csvs:
        first = csvs[0]
        target = out_dir / "telco_churn_kaggle.csv"
        shutil.copy(first, target)
        logger.info(f"Kaggle CSV normalized as: {target}")
    else:
        logger.warning("Could not find CSV with expected pattern; please check files.")

    print(f"Kaggle data saved to: {out_dir}")

if __name__ == "__main__":
    main()
