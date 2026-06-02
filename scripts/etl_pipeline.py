from pathlib import Path
import pandas as pd

RAW_DIR = Path("data/raw")
PROCESSED_DIR = Path("data/processed")

PROCESSED_DIR.mkdir(exist_ok=True)

csv_files = list(RAW_DIR.glob("*.csv"))

print(f"Found {len(csv_files)} CSV files")

for file in csv_files:

    print("\n" + "=" * 60)
    print(f"Processing: {file.name}")

    df = pd.read_csv(file)

    # Standardize column names
    df.columns = (
        df.columns
        .str.strip()
        .str.lower()
        .str.replace(" ", "_")
    )

    # Remove duplicates
    df = df.drop_duplicates()

    # Save cleaned file
    output_file = PROCESSED_DIR / file.name
    df.to_csv(output_file, index=False)

    print(f"Saved: {output_file}")