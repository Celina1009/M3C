from pathlib import Path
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
    print('=' * 60)
    subprocess.run([sys.executable, str(script)], cwd=ROOT, check=True)

def main():
    # Check required source files
    required_files = [
        RAW / "FY2023 recipient data.csv",
        RAW / "GDX_FY23.xlsx",
        RAW / "GDX_FY24.xlsx",
        RAW / "GDX_FY25.xlsx",
        CLEANED / "IntegrationReady_FY2023_VA_Disability_Recipients.csv",
        CLEANED / "IntegrationReady_FY2024_VA_Disability_Recipients.csv",
        CLEANED / "IntegrationReady_FY2025_VA_Disability_Recipients.csv",
    ]

    missing = [str(path.relative_to(ROOT)) for path in required_files if not path.exists()]

    if missing:
        print("ERROR: Required input files are missing:")
        for file in missing:
            print(f" - {file}")
        sys.exit(1)

    # Download VetPop only if it is not already available
    vetpop_file = RAW / "VetPop2023 county data.csv"
    if not vetpop_file.exists():
        run_script("download_vetpop.py")

    # Run data preparation, integration, and analysis
    run_script("prepare_gdx_integration.py")
    run_script("prepare_vetpop.py")
    run_script("integrate_datasets.py")
    run_script("analyze_va_data.py")

    print("\n" + "=" * 60)
    print("PROJECT PIPELINE COMPLETED SUCCESSFULLY")
    print("Integrated datasets: data/processed/integrated/")
    print("Analysis outputs: results/analysis/")
    print("=" * 60)

if __name__ == "__main__":
    main()
