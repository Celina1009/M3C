
from pathlib import Path
import shutil
import subprocess
import sys

ROOT = Path(__file__).resolve().parent.parent
SCRIPTS = ROOT / "scripts"
RAW = ROOT / "data" / "raw"
CLEANED = ROOT / "data" / "cleaned"


def run_script(script_name):
    script = SCRIPTS / script_name
    print(f"\n{'=' * 60}")
    print(f"Running: {script_name}")
    print("=" * 60)
    subprocess.run([sys.executable, str(script)], cwd=ROOT, check=True)


def main():
    RAW.mkdir(parents=True, exist_ok=True)
    CLEANED.mkdir(parents=True, exist_ok=True)

    # Download VetPop if it is missing
    vetpop = RAW / "VetPop2023 county data.csv"
    if not vetpop.exists():
        run_script("download_vetpop.py")

    # Map repository filenames to the names expected by the existing scripts
    input_files = {
        "FY2023_VA Disability Compensation Recipients by County.csv":
            "FY2023 recipient data.csv",
        "FY2024_VA Disability Compensation Recipients by County.csv":
            "FY2024 recipient data.csv",
        "FY2025_VA Disability Compensation Recipients by County.csv":
            "FY2025 recipient data.csv",
        "GDX_FY23.xlsx": "GDX_FY23.xlsx",
        "GDX_FY24.xlsx": "GDX_FY24.xlsx",
        "GDX_FY25.xlsx": "GDX_FY25.xlsx",
        "VetPop2023 County Data.csv": "VetPop2023 county data.csv",
    }

    # Verify and stage raw inputs
    for expected_name, raw_name in input_files.items():
        source = RAW / raw_name
        if not source.exists():
            raise FileNotFoundError(f"Missing required input: {source}")
        shutil.copy2(source, ROOT / expected_name)

    # Clean raw datasets
    run_script("clean_va_data.py")

    # Verify cleaning outputs
    cleaned_files = [
        "Cleaned_FY2023_VA Disability Compensation Recipients by County.csv",
        "Cleaned_FY2024_VA Disability Compensation Recipients by County.csv",
        "Cleaned_FY2025_VA Disability Compensation Recipients by County.csv",
        "Cleaned_GDX_FY23.csv",
        "Cleaned_GDX_FY24.csv",
        "Cleaned_GDX_FY25.csv",
        "Cleaned_VetPop2023 County Data.csv",
    ]

    for filename in cleaned_files:
        path = ROOT / filename
        if not path.exists():
            raise FileNotFoundError(f"Cleaning did not produce: {filename}")
        shutil.copy2(path, CLEANED / filename)

    # Standardize datasets
    run_script("standardize_cleaned_data.py")

    standardized_files = [
        "IntegrationReady_FY2023_VA_Disability_Recipients.csv",
        "IntegrationReady_FY2024_VA_Disability_Recipients.csv",
        "IntegrationReady_FY2025_VA_Disability_Recipients.csv",
        "IntegrationReady_GDX_FY2023.csv",
        "IntegrationReady_GDX_FY2024.csv",
        "IntegrationReady_GDX_FY2025.csv",
        "IntegrationReady_VetPop2023_County.csv",
    ]

    for filename in standardized_files:
        path = ROOT / filename
        if not path.exists():
            raise FileNotFoundError(f"Standardization did not produce: {filename}")
        shutil.copy2(path, CLEANED / filename)

    # Run integration and analysis
    run_script("prepare_gdx_integration.py")
    run_script("prepare_vetpop.py")
    run_script("integrate_datasets.py")
    run_script("analyze_va_data.py")

    # Remove temporary copies created in the project root
    temporary_files = list(ROOT.glob("Cleaned_*.csv"))
    temporary_files += list(ROOT.glob("IntegrationReady_*.csv"))
    temporary_files += [
        ROOT / "FY2023_VA Disability Compensation Recipients by County.csv",
        ROOT / "FY2024_VA Disability Compensation Recipients by County.csv",
        ROOT / "FY2025_VA Disability Compensation Recipients by County.csv",
        ROOT / "GDX_FY23.xlsx",
        ROOT / "GDX_FY24.xlsx",
        ROOT / "GDX_FY25.xlsx",
        ROOT / "VetPop2023 County Data.csv",
    ]

    for file in temporary_files:
        file.unlink(missing_ok=True)

    print("\n" + "=" * 60)
    print("PROJECT PIPELINE COMPLETED SUCCESSFULLY")
    print("Cleaning, standardization, integration, and analysis completed.")
    print("=" * 60)


if __name__ == "__main__":
    main()
