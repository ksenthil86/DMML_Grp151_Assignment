import os
import pandas as pd
import logging
import glob

logging.basicConfig(
    filename='logs/data_validation.log',
    level=logging.INFO,
    format='%(asctime)s %(levelname)s:%(message)s'
)

def validate_dataset(folder_path, base_folder):
    all_csv_files = [f for f in glob.glob(os.path.join(folder_path, '**', '*.csv'), recursive=True)]
    print(f"Found {len(all_csv_files)} CSV files in {folder_path} and subdirectories")
    report_rows = []

    for file_path in all_csv_files:
        print(f"Validating {file_path}...")
        df = pd.read_csv(file_path)

        missing = df.isnull().sum().to_dict()
        duplicates = df.duplicated().sum()
        dtypes = df.dtypes.apply(lambda x: str(x)).to_dict()
        unique = df.nunique().to_dict()
        stats = df.describe(include='number').to_dict()

        columns = df.columns.tolist()
        for col in columns:
            row = {
                'source': base_folder,
                'file': os.path.relpath(file_path, folder_path),
                'column': col,
                'missing_values': missing.get(col, ''),
                'data_type': dtypes.get(col, ''),
                'unique_values': unique.get(col, ''),
                'mean': stats.get('mean', {}).get(col, ''),
                'std': stats.get('std', {}).get(col, ''),
                'min': stats.get('min', {}).get(col, ''),
                'max': stats.get('max', {}).get(col, ''),
                'duplicate_rows': duplicates if col == columns[0] else ''
            }
            report_rows.append(row)
            logging.info(
                f"Source: {base_folder}, File: {file_path}, Column: {col}, Missing: {row['missing_values']}, "
                f"Type: {row['data_type']}, Unique: {row['unique_values']}, "
                f"Mean: {row['mean']}, Std: {row['std']}, Min: {row['min']}, Max: {row['max']}, "
                f"Duplicates: {row['duplicate_rows']}"
            )
    return report_rows

if __name__ == "__main__":
    os.makedirs("logs", exist_ok=True)

    folders = [
        ("data/rawfinal/kaggle/", "kaggle"),
        ("data/rawfinal/huggingface/", "huggingface")
    ]

    report_rows = []
    for folder_path, base_folder in folders:
        report_rows.extend(validate_dataset(folder_path, base_folder))

    # Append both datasets' results into a single CSV report
    report_df = pd.DataFrame(report_rows)
    report_path = os.path.join("logs", "data_quality_report.csv")
    report_df.to_csv(report_path, index=False)
    print(f"CSV report saved as {report_path}")