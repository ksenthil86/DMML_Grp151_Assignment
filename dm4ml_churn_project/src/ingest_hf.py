import pandas as pd
from pathlib import Path
from datasets import load_dataset
from common import load_config, ts_dir, setup_logger, ensure_dirs

def main():
    cfg = load_config()
    logger = setup_logger("ingest_hf", cfg["paths"]["logs_dir"])
    raw_root = Path(cfg["paths"]["raw_hf_root"])
    ensure_dirs(raw_root)

    out_dir = ts_dir(raw_root)
    hf_ds = cfg["huggingface"]["dataset"]
    split = cfg["huggingface"]["split"]
    logger.info(f"Loading HF dataset: {hf_ds} split={split}")

    ds = load_dataset(hf_ds, split=split)
    df = ds.to_pandas()
    out_path = out_dir / "customer_churn_hf.csv"
    df.to_csv(out_path, index=False)
    logger.info(f"HF CSV saved: {out_path} rows={len(df)}")
    print(f"HF data saved to: {out_path}")

if __name__ == "__main__":
    main()
