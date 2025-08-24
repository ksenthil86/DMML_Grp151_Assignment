import shutil
from pathlib import Path
import glob

def store_latest_raw_data(src_glob, source_name, raw_root="data/rawfinal"):
    # Find all matching files, sort by modified time, pick latest
    files = glob.glob(src_glob, recursive=True)
    if not files:
        print(f"No files found for pattern: {src_glob}")
        return
    latest_file = max(files, key=lambda x: Path(x).stat().st_mtime)
    dest_dir = Path(raw_root) / source_name
    dest_dir.mkdir(parents=True, exist_ok=True)
    dest_file = dest_dir / Path(latest_file).name
    shutil.copy(latest_file, dest_file)
    print(f"Stored {latest_file} to {dest_file}")

if __name__ == "__main__":
    # Use glob to match files regardless of date in path
    kaggle_glob = "/Users/senthilkumarkuppan/Downloads/dm4ml_churn_project/data/raw/kaggle/telco/*/telco_churn_kaggle.csv"
    hf_glob = "/Users/senthilkumarkuppan/Downloads/dm4ml_churn_project/data/raw/hf/customer_churn/*/customer_churn_hf.csv"
    store_latest_raw_data(kaggle_glob, "kaggle")
    store_latest_raw_data(hf_glob, "huggingface")