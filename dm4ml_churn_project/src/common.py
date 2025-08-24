import os, sys, json, logging, datetime, pathlib, yaml
from pathlib import Path

def ts_dir(base: Path) -> Path:
    t = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
    d = base / t
    d.mkdir(parents=True, exist_ok=True)
    return d

def load_config(cfg_path: str = "configs/config.yaml") -> dict:
    with open(cfg_path, "r") as f:
        return yaml.safe_load(f)

def setup_logger(name: str, log_dir: str, level=logging.INFO):
    Path(log_dir).mkdir(parents=True, exist_ok=True)
    logger = logging.getLogger(name)
    logger.setLevel(level)
    if not logger.handlers:
        fh = logging.FileHandler(Path(log_dir) / f"{name}.log")
        fmt = logging.Formatter("%(asctime)s %(levelname)s %(message)s")
        fh.setFormatter(fmt)
        logger.addHandler(fh)
        sh = logging.StreamHandler(sys.stdout)
        sh.setFormatter(fmt)
        logger.addHandler(sh)
    return logger

def find_latest_file(root: str, pattern: str):
    rootp = Path(root)
    if not rootp.exists():
        return None
    candidates = sorted(rootp.glob(f"**/{pattern}"))
    return candidates[-1] if candidates else None

def ensure_dirs(*paths):
    for p in paths:
        Path(p).mkdir(parents=True, exist_ok=True)
