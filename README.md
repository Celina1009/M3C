
# VA Disability Compensation Recipients and Expenditures by County

## 1. Project Summary

### Overview:
This project investigates geographic and temporal changes in Department of Veterans Affairs (VA) disability compensation recipients and expenditures across U.S. counties from Fiscal Year 2023 through Fiscal Year 2025. By examining recipient counts, VA expenditures, and estimated veteran population, we aim to understand how disability compensation distribution changes across counties.
To execute the project, we will build an automated data curation pipeline that retrieves, cleans, validates, and integrates these datasets using compatible geographic identifiers, such as county FIPS codes.
Our workflow follows five stages:
1.	Acquisition and Integrity: Download raw files from data.va.gov and va.gov and verify them with SHA-256 checksums.
2.	Quality Profiling: Assess accuracy, completeness, timeliness, and consistency.
3.	Cleaning and Harmonization: Standardize formats, units, and county identifiers across datasets and years, and handle missing values.
4.	Integration: Join the cleaned datasets on county FIPS code and fiscal year.
5.	Analysis: Measure county-level changes in recipients and expenditures, and visualize the results.
We will document data limitations, including differences in expenditure reporting methods and the use of projected veteran population figures, to support reproducible analysis.


### Research Questions:
How did VA disability compensation recipient counts and expenditures change across U.S. counties from FY2023 to FY2025?

### Motivation

### Summary of Findings
Between FY2023 and FY2025, disability compensation recipient counts and compensation and pension expenditures increased across most counties, with mean growth rates of 11.47% and 17.33%, respectively. The two variables exhibited a moderate positive correlation, although growth varied geographically. Incorporating VetPop2023 further revealed an average estimated county-level recipient rate of 30.82% in FY2023, with more extreme rates observed among counties with smaller veteran populations.

## 2. Contributors

### Celina Saeki

### Monika Saravanakumar

### Manasa Thangappan

### Millie Chu

## 3. Storage and Organization


## 4. Data Description and Profiling

### 4.1 VA Disability Compensation Recipients by County

- **Source:** U.S. Department of Veterans Affairs (VA), National Center for Veterans Analysis and Statistics.
- **Data:** Annual disability compensation recipient counts by county.
- **Fiscal years:** FY2023, FY2024, FY2025.
- **Format:** CSV.
- **Storage:** `data/raw/`
- **GitHub:** Original files are included in the repository.

**Source pages:**
- [FY2023 Disability Compensation Recipients by County](https://catalog.data.gov/dataset/fy-2023-disability-compensation-recipients-by-county)
- [FY2024 Disability Compensation Recipients by County](https://catalog.data.gov/dataset/fy-2024-disability-compensation-recipients-by-county)
- [FY2025 Disability Compensation Recipients by County](https://catalog.data.gov/dataset/fy-2025-disability-compensation-recipients-by-county)

**Local file timestamp date:** November 13, 2026.

**Description:** Number of veterans receiving disability compensation in each county at the end of each fiscal year
**Variables:**  FIPS code, county name, total recipients
**Ethical and Legal Considerations:**

### 4.2 Geographic Distribution of VA Expenditures (GDX)

- **Source:** U.S. Department of Veterans Affairs.
- **Data:** VA expenditures by geographic area and program.
- **Fiscal years:** FY2023, FY2024, FY2025.
- **Format:** Excel workbooks.
- **Storage:** `data/raw/`
- **GitHub:** Original files are included in the repository.
- **Source page:** [VA Geographic Distribution of Expenditures](https://www.va.gov/vetdata/Expenditures.asp)

**Local file timestamp date:** November 13, 2026.
**Description:** VA spending by county and program, including Compensation & Pension 
**Variables:** State, county name, C\&P expenditures | Compare spending patterns with changes in recipient counts
**Ethical and Legal Considerations:**

### 4.3 VetPop2023 County Data

- **Source:** U.S. Department of Veterans Affairs.
- **Data:** Projected veteran population by county, including demographic categories.
- **Format:** CSV.
- **Original filename:** `VetPop2023 county data.csv`
- **Size:** Approximately 64 MB.
- **Storage:** University of Illinois Box.
- **Source page:** [VetPop2023 County Data](https://catalog.data.gov/dataset/vetpop2023-county-data-9l)

**Local file timestamp date:** November 13, 2026.
**Description:** Estimated and projected veteran population by county, age group, and sex
**Variables:** FIPS, date, veterans
**Ethical and Legal Considerations:**


### 4.4 Data Integrity Verification


## 5. Data Quality Assessment

### 5.1 Pre-Integration Data Quality Assessment

#### Accuracy

#### Completeness

#### Timeliness

#### Consistency


### 5.2 Post-Integration Data Quality Assessment

#### Accuracy
The accuracy of geographic matching was supported by standardized FIPS codes, state and county name matching, and one-to-one merge validation. However, replacing missing or unparseable recipient values with zeros during cleaning may introduce inaccuracies, as these values may represent suppressed or unavailable information rather than actual zero counts.

#### Completeness
All county-level recipient records were retained during integration, with match rates exceeding 99% for both GDX and VetPop2023 across all three fiscal years. Unmatched records were retained with missing values rather than removed. Additionally, indirect expenditure values are unavailable in the FY2023 integrated dataset due to differences in expenditure reporting. These limitations reduce the coverage of certain analyses despite the high overall match rates.

#### Timeliness
The recipient and expenditure datasets were aligned by fiscal year from FY2023 to FY2025. However, the integrated datasets use the September 30, 2023 veteran population projection as a fixed baseline. This does not account for subsequent changes in veteran populations. Therefore, the population-adjusted analysis was restricted to FY2023 to maintain temporal alignment. The timeliness of the original source publications was not independently verified.

#### Consistency
Standardized FIPS codes, column names, monetary units, and duplicate checks improved structural consistency across the integrated datasets. However, semantic inconsistencies remain due to changes in geographic boundaries and expenditure reporting across fiscal years. Furthermore, GDX compensation and pension expenditures cover a broader category of benefits than disability compensation alone. These differences should be considered when interpreting longitudinal trends and relationships between recipient counts and expenditures.

## 6. Data Cleaning

### 6.1 VA Disability Compensation Recipients by County

### 6.2 Geographic Distribution of VA Expenditures (GDX)

### 6.3 VetPop2023 County Data


## 7. Data Integration

### Merge Statistics

### Integration Limitations


## 8. Findings

### County-Level Recipient Growth
Between FY2023 and FY2025, disability compensation recipient counts increased in 2,951 counties, decreased in 142 counties, and remained unchanged in 43 counties. Among counties with valid percentage growth calculations, the mean and median growth rates were 11.47% and 11.35%, respectively, indicating widespread recipient growth across counties.

### County-Level Expenditure Growth
Compensation and pension expenditures increased in 2,968 counties and decreased in 167 counties. The mean and median growth rates were 17.33% and 16.69%, respectively. Compared with recipient growth, expenditure growth was generally higher and exhibited greater variability across counties.

### Relationship Between Recipient and Expenditure Growth
The correlation coefficient of 0.49 indicates a moderate positive relationship between recipient and expenditure growth. However, changes in recipient counts alone do not fully explain expenditure growth, as other factors, such as disability ratings, compensation rates, and additional benefits, may also contribute.

### State-Level Comparisons
**Mississippi, Delaware, and Utah** exhibited the highest recipient growth rates among the states analyzed, while **Minnesota, Oregon, and Nebraska** exhibited the lowest. Expenditure growth exceeded recipient growth in all ten states displayed in the visualization.

### Veteran Population-Adjusted Analysis
Using VetPop2023, we calculated estimated disability compensation recipient rates for 3,135 counties. The mean and median county-level recipient rates were 30.82% and 30.18%, respectively, with the middle 50% ranging from 25.90% to 34.96%.

### Method:
The analysis was conducted using Python, primarily Pandas, NumPy, and Matplotlib. The following steps were performed:

- Used the integrated dataset to alculate absolute and percentage changes in county-level recipient counts and expenditures between FY2023 and FY2025.

- Excluded undefined percentage changes and generated histograms to examine growth distributions.

- Examined the relationship between recipient and expenditure growth using a scatterplot and Pearson correlation.

- Aggregated county-level records by state and visualized growth comparisons using a horizontal bar chart.

- Calculated estimated FY2023 recipient rates using VetPop2023 population projections, excluding missing or nonpositive population values. Generated a histogram and scatterplot to examine recipient rate distributions and their relationship with veteran population size.

## 9. Reproducing the Analysis

### Workflow Overview

The workflow consists of separate Python scripts covering data acquisition, cleaning, standardization, integration, quality assessment, and analysis. Each processing step produces intermediate or final outputs that support reproducibility and traceability throughout the data lifecycle.

### Individual Processing Steps

The processing and analysis scripts are located in the `scripts/` directory.

#### 1. Acquire and verify raw datasets

The original VA disability compensation recipient CSV files and GDX Excel workbooks for FY2023–FY2025 are included in the repository under `data/raw/`. The VetPop2023 dataset is stored externally on Box due to its file size and can be retrieved using:

```bash
python scripts/download_vetpop.py
```

Verify the integrity of all seven raw data files using:

```bash
sha256sum -c data/raw/SHA256SUMS.txt
```

- **Input:** Raw datasets from GitHub and Box.
- **Output:** All original data files in `data/raw/` with verified SHA-256 checksums.

#### 2. Clean the raw datasets

```bash
python scripts/clean_va_data.py
```

- **Input:** Raw VA disability compensation recipient, GDX expenditure, and VetPop2023 datasets.
- **Output:** Cleaned CSV files.

#### 3. Standardize the cleaned datasets

```bash
python scripts/standardize_cleaned_data.py
```

- **Input:** Cleaned CSV files.
- **Output:** Standardized `IntegrationReady_*.csv` files.

#### 4. Prepare GDX expenditure data for integration

```bash
python scripts/prepare_gdx_integration.py
```

- **Input:** Original GDX Excel workbooks and FY2023 recipient data for geographic matching.
- **Output:**
  - `data/processed/Prepared_GDX_FY2023.csv`
  - `data/processed/Prepared_GDX_FY2024.csv`
  - `data/processed/Prepared_GDX_FY2025.csv`
  - `data/processed/GDX_unmatched_geographies.csv`

#### 5. Prepare VetPop2023 data for integration

```bash
python scripts/prepare_vetpop.py
```

- **Input:** `data/raw/VetPop2023 county data.csv`
- **Output:** `data/processed/Prepared_VetPop_FY2023.csv`

#### 6. Integrate the three datasets and generate quality assessment reports

```bash
python scripts/integrate_datasets.py
```

- **Input:** Standardized recipient datasets, prepared GDX datasets, and prepared FY2023 veteran population data.
- **Output:**
  - `data/processed/integrated/Integrated_FY2023.csv`
  - `data/processed/integrated/Integrated_FY2024.csv`
  - `data/processed/integrated/Integrated_FY2025.csv`
  - `data/processed/integrated/Integration_QA_Summary.csv`
  - `data/processed/integrated/Integration_Unmatched_Geographies.csv`

#### 7. Perform data analysis and generate visualizations

```bash
python scripts/analyze_va_data.py
```

- **Input:** Integrated datasets stored in `data/processed/integrated/`:
  - `Integrated_FY2023.csv`
  - `Integrated_FY2024.csv`
  - `Integrated_FY2025.csv`
- **Output:** All analysis results are stored in `results/analysis/`.
  - CSV files:
    - `county_growth.csv`
    - `state_growth.csv`
    - `county_recipient_rates_fy2023.csv`
  - Visualizations:
    - `county_recipient_growth_histogram.png`
    - `county_expenditure_growth_histogram.png`
    - `county_growth_scatterplot.png`
    - `state_growth_comparison.png`
    - `county_recipient_rate_histogram.png`
    - `population_recipient_rate_scatterplot.png`

### Workflow Automation

## 10. Workflow

### Workflow Overview

### Individual Processing Steps

### Workflow Automation


## 11. Metadata and Data Documentation

### Data Dictionary

### Machine-Readable Metadata


## 12. Licensing

### Code License

### Data Licenses

#### VA Disability Compensation Recipients by County

#### Geographic Distribution of VA Expenditures (GDX)

#### VetPop2023 County Data

#### Integrated Dataset

### Third-Party Software
