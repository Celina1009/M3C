# VA Disability Compensation Recipients and Expenditures by County

## 1. Project Summary

### Overview:
This project investigates geographic and temporal changes in Department of Veterans Affairs (VA) disability compensation recipients and expenditures across U.S. counties from Fiscal Year 2023 through Fiscal Year 2025. By examining recipient counts, VA expenditures, and estimated veteran population, we aim to understand how disability compensation distribution changes across counties.

To execute the project, we will build an automated data curation pipeline that retrieves, cleans, validates, and integrates these datasets using compatible geographic identifiers, such as county FIPS codes.

Our workflow follows five stages:
1. Acquisition and Integrity: Download raw files from data.va.gov and va.gov and verify them with SHA-256 checksums.
2. Quality Profiling: Assess accuracy, completeness, timeliness, and consistency.
3. Cleaning and Harmonization: Standardize formats, units, and county identifiers across datasets and years, and handle missing values.
4. Integration: Join the cleaned datasets on county FIPS code and fiscal year.
5. Analysis: Measure county-level changes in recipients and expenditures, and visualize the results.

We will document data limitations, including differences in expenditure reporting methods and the use of projected veteran population figures, to support reproducible analysis.

### Research Questions:
How did VA disability compensation recipient counts and expenditures change across U.S. counties from FY2023 to FY2025?

### Motivation

Understanding how disability compensation recipients and expenditures vary across counties helps describe geographic differences in the distribution of VA benefits. Comparing FY2023 through FY2025 also allows us to identify changes in recipient counts and expenditures over time and examine how these changes relate across counties.

### Summary of Findings
Between FY2023 and FY2025, disability compensation recipient counts and compensation and pension expenditures increased across most counties, with mean growth rates of 11.47% and 17.33%, respectively. The two variables exhibited a moderate positive correlation, although growth varied geographically. Incorporating VetPop2023 further revealed an average estimated county-level recipient rate of 30.82% in FY2023, with more extreme rates observed among counties with smaller veteran populations.

### Contributors

Celina Saeki

Monika Saravanakumar

Manasa Thangappan

Millie Chu

## 3. Storage and Organization

The repository is organized into separate folders for raw data, cleaned data, processed datasets, analysis results, scripts, and documentation.

- `data/raw/` contains the original recipient CSV files and GDX Excel workbooks. The large VetPop2023 dataset is stored externally on University of Illinois Box.
- `data/cleaned/` contains cleaned and standardized datasets.
- `data/processed/` contains prepared datasets and integrated annual files.
- `data/processed/integrated/` contains the final integrated datasets and quality assessment reports.
- `results/analysis/` contains the analysis CSV files and visualizations.
- `scripts/` contains the Python scripts for data preparation, integration, analysis, and workflow automation.
- `docs/` contains source documentation and supporting project information.

## 4. Data Description and Profiling

### 4.1 VA Disability Compensation Recipients by County

- **Source:** U.S. Department of Veterans Affairs (VA), National Center for Veterans Analysis and Statistics.
- **Data:** Annual disability compensation recipient counts by county.
- **Fiscal years:** FY2023, FY2024, FY2025.
- **Variables:** FIPS code, county name, total recipients
- **Description:** Number of veterans receiving disability compensation in each county at the end of each fiscal year
- **Format:** CSV.
- **Storage:** `data/raw/`
- **GitHub:** Original files are included in the repository.

**Source pages:**
- [FY2023 Disability Compensation Recipients by County](https://catalog.data.gov/dataset/fy-2023-disability-compensation-recipients-by-county)
- [FY2024 Disability Compensation Recipients by County](https://catalog.data.gov/dataset/fy-2024-disability-compensation-recipients-by-county)
- [FY2025 Disability Compensation Recipients by County](https://catalog.data.gov/dataset/fy-2025-disability-compensation-recipients-by-county)

**Local file timestamp date:** November 13, 2026.

**Ethical and Legal Considerations:**

The VA metadata identifies the FY2023, FY2024, and FY2025 recipient datasets as CC0 1.0. We retain source citations to document provenance and help others locate the original data.

Blank numeric cells can represent suppressed counts and must not be interpreted as observed zeros. Suppressed values should remain missing, and users should not attempt to reconstruct them from totals or demographic categories. The current cleaning process replaces missing or unparseable numeric values with zero, so the integrated outputs do not fully preserve this distinction. This limitation can affect growth calculations and must be considered when interpreting the findings.

These datasets measure administrative participation in disability compensation at fiscal year end. They should not be interpreted as direct measures of disability prevalence, unmet need, or the quality of services available in a county.

### 4.2 Geographic Distribution of VA Expenditures (GDX)

- **Source:** U.S. Department of Veterans Affairs.
- **Data:** VA expenditures by geographic area and program.
- **Fiscal years:** FY2023, FY2024, FY2025.
- **Variables:** State, county name, C&P expenditures
- **Description:** VA spending by county and program, including Compensation & Pension
- **Format:** Excel workbooks.
- **Storage:** `data/raw/`
- **GitHub:** Original files are included in the repository.
- **Source page:** [VA Geographic Distribution of Expenditures](https://www.va.gov/vetdata/Expenditures.asp)

**Local file timestamp date:** November 13, 2026.

**Ethical and Legal Considerations:**

The policy wording below distinguishes GDX’s reuse basis from an explicit CC0 declaration.

The inspected GDX workbooks do not explicitly declare a CC0 license. Their documented reuse basis is the VA’s [Copyright Policy](https://department.va.gov/copyright-policy/), which states that government-produced materials on VA websites are not copyright protected while distinguishing copyrights transferred to the government. The reports identify VA’s National Center for Veterans Analysis and Statistics as their producer. We retain attribution and do not relabel the workbooks as CC0.

Compensation & Pension expenditures include benefits beyond disability compensation alone. Additionally, FY2023 differs from later years in reporting scope. Converting thousands of dollars to dollars resolves the unit difference but does not establish that the expenditure categories are directly comparable. Spending changes across this reporting break therefore require careful qualification.

### 4.3 VetPop2023 County Data

- **Source:** U.S. Department of Veterans Affairs.
- **Data:** Projected veteran population by county, including demographic categories.
- **Format:** CSV.
- **Original filename:** `VetPop2023 county data.csv`
- **Variables:** FIPS, date, veterans
- **Description:** Estimated and projected veteran population by county, age group, and sex
- **Size:** Approximately 64 MB.
- **Storage:** University of Illinois Box.
- **Source page:** [VetPop2023 County Data](https://catalog.data.gov/dataset/vetpop2023-county-data-9l)

**Local file timestamp date:** November 13, 2026.

**Ethical and Legal Considerations:**

The inspected VA metadata identifies VetPop2023 County Data 9L as CC0 1.0. We retain the source citation, model vintage, and reference date to support provenance and reuse.

VetPop contains modeled veteran population estimates and projections rather than observed counts of benefit recipients. Our integrated datasets use the September 30, 2023 population as a fixed baseline. It should not be presented as the actual veteran population in FY2024 or FY2025.

Population-adjusted recipient measures should be described as estimates based on the model. Small population denominators can produce extreme rates, and these rates should not be interpreted as precise disability-prevalence estimates or evidence of individual veterans’ circumstances.

### 4.4 Data Integrity Verification
Data integrity across all seven source files was verified prior to cleaning and integration by checking record counts, data types, missing values, duplicate records, geographic key formatting, and numeric sign constraints. In the FY2023–FY2025 VA Disability Compensation recipient files (3,147, 3,148, and 3,148 rows, respectively), zero exact duplicate rows and zero null values were found, all 15 columns were stored as expected integer or object types, and no negative recipient counts occurred; however, county_fips was stored as an integer (causing 4-digit codes for states with leading-zero FIPS prefixes and 1-digit 0 values for non-county rows to lose leading zeros) and county_fips == 0 appeared twice per year under OTHER FOREIGN COUNTRIES and UNKNOWN.

In the GDX files (3,819 rows in FY2023, 7,464 in FY2024, and 7,452 in FY2025), all rows carried join_status == "BLOCKED_MISSING_COUNTY_FIPS_IN_SOURCE_CSV" with no county_fips column present; 63 exact duplicate rows appeared in FY2023 and 5 in FY2024, state_fips_if_available was mostly null in FY2024 (7,358 of 7,464 missing) and FY2025 (7,346 of 7,452 missing), and negative values occurred in select expenditure columns (such as construction_usd and general_operating_usd in FY2023, category_2_usd in FY2024, and category_4_usd in FY2025).

Finally, IntegrationReady_VetPop2023_County.csv (781,200 rows across 3,150 unique county_fips values, 248 rows per FIPS) contained zero exact duplicates, zero nulls, and no negative veteran counts, but had 4-digit integer FIPS codes (78,864 rows) due to missing leading zeros and PARTIAL_DATE_AGE_SEX_OVERWRITTEN_AS_0_IN_SOURCE_CSV across all rows.

## 5. Data Quality Assessment

### 5.1 Pre-Integration Data Quality Assessment

#### Accuracy
Numeric counts in the VA Disability Compensation recipient files and VetPop2023 file are non-negative integers, supporting baseline numeric validity, but structural and source anomalies affect join and demographic accuracy. Specifically, GDX records are flagged as BLOCKED_MISSING_COUNTY_FIPS_IN_SOURCE_CSV, IntegrationReady_VetPop2023_County.csv carries PARTIAL_DATE_AGE_SEX_OVERWRITTEN_AS_0_IN_SOURCE_CSV across all 781,200 records (meaning granular age/sex/date cell labels cannot be trusted for disaggregated slicing), county_fips integer storage strips leading zeros from 4-digit FIPS codes, and GDX contains occasional negative expenditure entries (accounting adjustments/reversals) as well as exact duplicate rows in FY2023 (63) and FY2024 (5).

#### Completeness
Completeness varies substantially across datasets and fields. The FY2023–FY2025 recipient files and the VetPop2023 file have 0% missing values across all columns, though each dataset mixes county and non-county rows (e.g., 3 non_county_aggregate rows per year in recipients and 248 non_county_aggregate rows in VetPop2023). In contrast, GDX files lack a populated county_fips key altogether (100% blocked for county FIPS joins in the source exports), and state_fips_if_available is missing in 98.58% of FY2024 rows (7,358/7,464) and 98.58% of FY2025 rows (7,346/7,452).

#### Timeliness
The datasets span FY2023 through FY2025 for VA Disability Compensation recipients (fiscal_year values of 2023, 2024, and 2025) and GDX (fiscal_year values of 2023, 2024, and 2025), paired with a 2023 county projection baseline in VetPop2023 (IntegrationReady_VetPop2023_County.csv). While the recipient and GDX series provide multi-year coverage through FY2025, VetPop2023 represents a static FY2023 baseline rather than year-specific FY2024/FY2025 projections, and granular date attributes in VetPop2023 were overwritten as 0 in the source data.

#### Consistency
Cross-file and within-file consistency requires normalization before merging. Across all three sources, county_fips is stored as int64 rather than a zero-padded 5-character string, and non-county rows in the recipient tables share county_fips = 0 (OTHER FOREIGN COUNTRIES and UNKNOWN), creating duplicate county_fips values unless filtered to geo_level == "county". Furthermore, GDX schemas shift across fiscal years—FY2023 provides named program expenditure columns and state_abbr, whereas FY2024 and FY2025 use sheet_category, expenditure_type (direct/indirect), state_fips_if_available, and numbered category_*_usd columns (up to category_5_usd in FY2024 and category_8_usd in FY2025)—and VetPop2023 is structured in long cell-level blocks (248 rows per county_fips) rather than one row per county.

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
The FY2023–FY2025 VA Disability Compensation recipient files were standardized and filtered to establish a clean county-level baseline for integration. Non-county aggregate records (such as state totals, foreign countries, and unknown geographies) were excluded by retaining only rows where geo_level == "county" (3,144 counties in FY2023 and 3,145 counties in FY2024 and FY2025). County FIPS codes were normalized by stripping whitespace and trailing decimal suffixes (.0) and zero-padding to a uniform 5-character string format (county_fips), ensuring exact one-to-one key matching without duplicate FIPS entries. Recipient counts across total beneficiaries, Service-Connected Disability (SCD) rating brackets, age groups, and sex were validated as numeric fields before exporting the cleaned annual tables.

### 6.2 Geographic Distribution of VA Expenditures (GDX)
The FY2023–FY2025 Geographic Distribution of VA Expenditures (GDX) datasets were processed to isolate county-level financial records and harmonize expenditure schemas across fiscal years. Records were filtered to county geographies (geo_level == "county") and mapped into a consistent set of monetary indicators (total_direct_expenditure_usd, compensation_pension_usd, and total_indirect_expenditure_usd), consolidating separate direct and indirect expenditure sheets in FY2024 and FY2025 into single county-level records. Because the raw GDX CSV exports lacked populated 5-digit county_fips identifiers (BLOCKED_MISSING_COUNTY_FIPS_IN_SOURCE_CSV), geographic key validation and join-status flags were preserved so unmatched county records could be systematically tracked during the left-join integration step.

### 6.3 VetPop2023 County Data
The VetPop2023 county projection file (IntegrationReady_VetPop2023_County.csv, containing 781,200 rows across 3,150 counties) was cleaned and aggregated to establish a single FY2023 baseline veteran population per county. County FIPS codes were standardized to 5-digit zero-padded strings (county_fips), and veteran counts were verified as numeric values. Because the source file contained corrupted date/age/sex metadata (PARTIAL_DATE_AGE_SEX_OVERWRITTEN_AS_0_IN_SOURCE_CSV) across 248 projection and demographic cells per county, records were grouped by county_fips to produce a verified, deduplicated county-level baseline (veteran_population_fy2023) ready for one-to-one integration with the recipient and expenditure tables.

## 7. Data Integration

### Merge Statistics

The integration process uses county FIPS codes to combine recipient counts, GDX expenditure records, and the FY2023 VetPop population baseline. Recipient records are retained using left joins so that unmatched geographies remain visible in the final datasets rather than being silently dropped.

| Fiscal year | Recipient rows | GDX matched | GDX unmatched | VetPop matched | VetPop unmatched |
|---|---:|---:|---:|---:|---:|
| FY2023 | 3,144 | 3,135 | 9 | 3,135 | 9 |
| FY2024 | 3,145 | 3,135 | 10 | 3,144 | 1 |
| FY2025 | 3,145 | 3,135 | 10 | 3,144 | 1 |

No duplicate FIPS codes or unexpected row losses were identified in the integrated outputs.

### Integration Limitations

The unmatched FY2023 records consist of eight Connecticut historical county geographies and Puerto Rico (FIPS 72000). In FY2024 and FY2025, the unmatched records consist of nine Connecticut planning regions and Puerto Rico. Connecticut's geographic definitions changed, so these records were not forced into an artificial crosswalk.

Puerto Rico is retained in the recipient data but is not matched to the county-level GDX and VetPop datasets. The FY2023 GDX indirect expenditure field is unavailable in the implemented preparation and must not be interpreted as zero.

VetPop2023 is a fixed FY2023 population baseline used for population-adjusted analysis. It does not represent annual population estimates for FY2024 and FY2025.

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

- Used the integrated dataset to calculate absolute and percentage changes in county-level recipient counts and expenditures between FY2023 and FY2025.
- Excluded undefined percentage changes and generated histograms to examine growth distributions.
- Examined the relationship between recipient and expenditure growth using a scatterplot and Pearson correlation.
- Aggregated county-level records by state and visualized growth comparisons using a horizontal bar chart.
- Calculated estimated FY2023 recipient rates using VetPop2023 population projections, excluding missing or nonpositive population values. Generated a histogram and scatterplot to examine recipient rate distributions and their relationship with veteran population size.


## 9. Future Work

Several improvements could strengthen the accuracy and usefulness of this project. One important next step is to improve how suppressed recipient values are handled. The current cleaning process replaces missing or unparseable numeric values with zero, even though some blank values may represent suppressed information. Future work should preserve these values as missing and regenerate the cleaned, integrated, and analysis datasets to reduce potential inaccuracies in recipient growth calculations.

Another area for improvement is expenditure comparability across fiscal years. The GDX datasets use different reporting structures and expenditure categories across FY2023, FY2024, and FY2025. Although monetary values were standardized into dollars, the underlying reporting differences remain. Future work could investigate whether a consistent expenditure measure can be established across all three years or whether comparisons should be limited to more directly comparable categories.

Geographic matching could also be improved. The current analysis retains unmatched records, including Connecticut historical county geographies and Puerto Rico, rather than forcing them into potentially inaccurate county matches. Future work could investigate authoritative geographic crosswalks to determine whether additional records can be matched reliably while preserving the original geographic definitions.

The population-adjusted analysis could be expanded using veteran population estimates that correspond to FY2024 and FY2025. Currently, VetPop2023 provides only a fixed FY2023 population baseline. Using appropriately aligned population estimates would allow future analysis to examine how recipient rates change over time rather than relying on a single population reference year.

Finally, additional analysis could examine recipient characteristics such as age, sex, and disability-rating categories, provided that suppressed values and source-data limitations are addressed. The project could also benefit from further reproducibility testing, updated dependency documentation, and periodic updates to its metadata and data dictionary.


## 10. Challenges

One of the main challenges in this project was integrating multiple VA datasets that differed in structure, format, and geographic identifiers. The recipient datasets, GDX expenditure workbooks, and VetPop2023 population data were organized differently and required separate cleaning and standardization steps before they could be combined. Developing individual scripts for each processing stage and coordinating them through an automated pipeline helped address these differences.

Geographic matching was another significant challenge. Some source files contained FIPS codes stored as integers, which caused leading zeros to be lost. These identifiers had to be standardized into consistent five-character strings before integration. Additionally, the GDX source data did not provide populated county FIPS identifiers in its original CSV structure, requiring additional geographic preparation and matching. Connecticut's changing geographic definitions and Puerto Rico's territory-wide records also created unmatched observations. Rather than forcing potentially inaccurate matches, these records were retained and documented in the integration quality reports.

Data quality and missing values presented further difficulties. Some blank numeric values in the recipient datasets may represent suppressed information rather than actual zeros. The current cleaning process converts missing or unparseable numeric values to zero, which can affect recipient totals and percentage-change calculations. This limitation was documented, but correcting the treatment of suppressed values remains an important area for improvement.

Another challenge involved differences in expenditure reporting across fiscal years. The GDX workbooks use different layouts and categories, and FY2023 reporting differs from later years. Although the monetary values were standardized into dollars, this did not eliminate the underlying differences in reporting scope. Compensation and Pension expenditures also include benefits beyond disability compensation alone, requiring caution when interpreting expenditure trends.

The VetPop2023 dataset introduced additional limitations because it contains projected population estimates rather than observed recipient counts. Its long-format structure required aggregation to county-level population totals. Furthermore, the dataset provides a fixed FY2023 baseline, which cannot be treated as the actual veteran population for FY2024 or FY2025. Corrupted demographic metadata also limited the reliability of more detailed age- and sex-based analysis.

Finally, ensuring reproducibility required organizing source files, dependencies, and processing scripts so that another user could run the project. The large VetPop2023 source file had to be stored externally on University of Illinois Box, with a download script provided for retrieval. Existing processing scripts also expected specific filenames in the project root, so the automated pipeline stages temporary copies, transfers generated outputs into the appropriate folders, and removes temporary files after execution. Testing and coordinating these steps helped establish a more organized and repeatable workflow.

## 11. Reproducing the Analysis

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
  - Visualizations:
    - `county_recipient_growth_histogram.png`
    - `county_expenditure_growth_histogram.png`
    - `county_growth_scatterplot.png`
    - `state_growth_comparison.png`

### Workflow Automation

The complete project workflow can be run using the automation script:

```bash
python scripts/run_pipeline.py
```

This script runs the data preparation, integration, quality assessment, and analysis steps in sequence. It also downloads the VetPop2023 dataset from Box if the required raw file is not already available.

Before running the pipeline, install the required dependencies:

```bash
python -m pip install -r requirements.txt
```

The script generates the integrated datasets, quality assessment reports, analysis CSV files, and visualizations in their respective output folders.

## 12. Metadata and Data Documentation

### Data Dictionary
#### Overview

This dictionary describes the integrated FY2023–FY2025 datasets and the county- and state-level growth outputs.

The integrated datasets combine:

- VA Disability Compensation Recipients by County.
- Geographic Distribution of VA Expenditures (GDX).
- The fixed FY2023 veteran population baseline from VetPop2023.

#### Integrated Files

- [Integrated_FY2023.csv](data/processed/integrated/Integrated_FY2023.csv)
- [Integrated_FY2024.csv](data/processed/integrated/Integrated_FY2024.csv)
- [Integrated_FY2025.csv](data/processed/integrated/Integrated_FY2025.csv)

Each integrated file contains 21 columns. A row represents a retained recipient geography within one fiscal year. Most rows represent counties or county equivalents, but the Puerto Rico aggregate is also retained.

The expected unique key across the three files is the combination of `county_fips` and `fiscal_year`.

#### Important Interpretation Rules

- FIPS codes are identifiers, not quantities. Read them as text to preserve leading zeros.
- Disability-rating fields ending in `_pct` contain recipient counts. The percentage in the field name describes the disability-rating band.
- Recipient counts represent fiscal-year-end observations, while expenditures cover the fiscal year.
- `veteran_population_fy2023` is the same FY2023 modeled population baseline in all three annual files.
- Expenditure values are nominal U.S. dollars; they have not been adjusted for inflation.
- Missing values and observed zeros have different meanings.

#### Known Suppression Limitation

The original recipient datasets contain suppressed numeric values represented by blank cells. The current cleaning process replaces missing or unparseable numeric values with zero.

Therefore, zeros in the integrated recipient fields cannot always be interpreted as observed zero recipients. Suppressed values should be restored as missing values before final analysis. This limitation affects totals and demographic fields.

### 1. Integrated Dataset Variables

| Variable | Data type | Unit | Definition and interpretation |
|---|---|---|---|
| `fiscal_year` | Integer | Year | Fiscal year associated with the recipient and expenditure observations: 2023, 2024, or 2025. This does not change the reference year of the fixed population baseline. |
| `county_fips` | String | Geographic identifier | Five-character geographic code used for integration. Leading zeros must be preserved. The retained Puerto Rico code, `72000`, represents a territory-wide aggregate rather than an individual county. |
| `state_name` | String | Geographic name | Uppercase state, District of Columbia, or Puerto Rico label associated with the recipient record. |
| `geo_level` | String | Category | Geographic classification assigned during recipient standardization. All retained integrated records currently have the value `county`. This classification incorrectly includes the Puerto Rico aggregate and requires review. |
| `total_recipients` | Integer | Recipients | Total number of veterans receiving disability compensation at fiscal year end. Source suppression currently may be represented as zero. |
| `scd_rating_0_to_20_pct` | Integer | Recipients | Number of recipients with a service-connected disability rating between 0% and 20%. The field contains a count, not a percentage. |
| `scd_rating_30_to_40_pct` | Integer | Recipients | Number of recipients with a service-connected disability rating between 30% and 40%. |
| `scd_rating_50_to_60_pct` | Integer | Recipients | Number of recipients with a service-connected disability rating between 50% and 60%. |
| `scd_rating_70_to_90_pct` | Integer | Recipients | Number of recipients with a service-connected disability rating between 70% and 90%. |
| `scd_rating_100_pct` | Integer | Recipients | Number of recipients with a service-connected disability rating of 100%. |
| `age_17_to_44` | Integer | Recipients | Number of disability compensation recipients aged 17–44 at fiscal year end. |
| `age_45_to_64` | Integer | Recipients | Number of disability compensation recipients aged 45–64 at fiscal year end. |
| `age_65_plus` | Integer | Recipients | Number of disability compensation recipients aged 65 or older at fiscal year end. |
| `male_recipients` | Integer | Recipients | Number of disability compensation recipients reported as male. |
| `female_recipients` | Integer | Recipients | Number of disability compensation recipients reported as female. |
| `total_direct_expenditure_usd` | Numeric, nullable | U.S. dollars | For FY2024 and FY2025, total county direct expenditures from GDX. For FY2023, the source's total-expenditure value is stored under this name after conversion from thousands of dollars. The FY2023 definition is not necessarily equivalent to later direct expenditures. |
| `compensation_pension_usd` | Numeric, nullable | U.S. dollars | County Compensation & Pension expenditures. FY2023 monetary values are multiplied by 1,000; later values are already in dollars. This is broader than disability compensation alone, and reporting scope differs between FY2023 and later years. |
| `total_indirect_expenditure_usd` | Numeric, nullable | U.S. dollars | County indirect expenditures from the FY2024 and FY2025 GDX workbooks. This field is unavailable in the FY2023 integrated file and must not be interpreted as zero spending. |
| `gdx_match` | String | Match category | Outcome of the recipient-to-GDX left join. Values are `MATCHED` and `NO_GDX_MATCH`. |
| `veteran_population_fy2023` | Numeric, nullable | Modeled veterans | Estimated veteran population for September 30, 2023, aggregated across the VetPop age and sex categories for each geography. The same baseline is joined to every fiscal year. |
| `vetpop_match` | String | Match category | Outcome of the recipient-to-FY2023-population left join. Values are `MATCHED` and `NO_VETPOP_MATCH`. |

#### Missing Values and Match Categories

| Field or category | Meaning |
|---|---|
| Suppressed recipient value | The source does not publish the numeric value. It should remain missing; the current cleaner instead converts it to zero. |
| Blank expenditure with `NO_GDX_MATCH` | The retained recipient geography has no matching record in the prepared GDX table. |
| Blank population with `NO_VETPOP_MATCH` | The retained recipient geography has no matching record in the prepared FY2023 population table. |
| Blank FY2023 `total_indirect_expenditure_usd` | The field is unavailable in the implemented FY2023 preparation. This is not evidence of zero indirect expenditure. |
| `MATCHED` | A corresponding geographic record was found. This indicates linkage success, not a guarantee of substantive accuracy or cross-year comparability. |
| `NO_GDX_MATCH` | No corresponding prepared GDX record was found. |
| `NO_VETPOP_MATCH` | No corresponding prepared FY2023 population record was found. |

Demographic categories should not be added across different dimensions. For example, age-group counts and sex counts describe overlapping populations. Summing them together would double-count recipients. Unknown demographic information and suppression can also prevent category totals from matching the overall recipient count.

### 2. County Growth Output

**File:** [county_growth.csv](results/analysis/county_growth.csv)

This table contains FY2023–FY2025 percentage-change calculations indexed by geography. Its geographic identifiers are the union of those appearing across the integrated years, so not every row has comparable observations in both endpoint years.

| Variable | Data type | Unit | Definition or calculation |
|---|---|---|---|
| `county_fips` | String | Geographic identifier | Identifier used to align observations across fiscal years. Preserve leading zeros. |
| `perc_recp` | Numeric, nullable | Percent | Percentage change in total recipients: `100 × (FY2025 total_recipients − FY2023 total_recipients) / FY2023 total_recipients`. |
| `perc_exp` | Numeric, nullable | Percent | Computed percentage difference in C&P expenditure: `100 × (FY2025 compensation_pension_usd − FY2023 compensation_pension_usd) / FY2023 compensation_pension_usd`. |

#### Interpretation and Missingness

- Missing endpoint observations produce missing percentage changes.
- A zero FY2023 denominator makes percentage change undefined. The current county analysis replaces infinite results with missing values.
- Suppressed recipient counts represented as zero can create artificial declines or undefined growth. Recipient-change results therefore require correction and regeneration.
- `perc_exp` crosses the FY2023 expenditure-definition break. It should not be interpreted as a validated like-for-like spending growth measure without additional harmonization.
- Different Connecticut geographic systems appear across years. A geographic code appearing in only one endpoint year cannot support a direct endpoint comparison.

### 3. State Growth Output

**File:** [state_growth.csv](results/analysis/state_growth.csv)

This table aggregates retained integrated records by `state_name` and fiscal year before calculating FY2023–FY2025 changes.

| Variable | Data type | Unit | Definition or calculation |
|---|---|---|---|
| `state_name` | String | Geographic name | State or District of Columbia label used to aggregate the retained records. |
| `recipient_growth` | Numeric | Percent | `100 × (sum of FY2025 recipients − sum of FY2023 recipients) / sum of FY2023 recipients`. |
| `expenditure_growth` | Numeric | Percent | `100 × (sum of FY2025 C&P expenditures − sum of FY2023 C&P expenditures) / sum of FY2023 C&P expenditures`. |

#### Interpretation and Missingness

The current script drops rows with missing growth in either measure. The resulting file contains 49 states and the District of Columbia; Connecticut and Puerto Rico are absent.

State sums reflect the retained records and the current missing-value treatment. They should not automatically be described as complete published state totals. Suppressed recipient counts currently represented as zero can understate totals. After suppression is restored, partial and entirely missing groups require explicit handling.

The expenditure-growth measure also crosses the FY2023 reporting-definition break and requires the same qualification as the county expenditure measure.

### 4. Provenance and Maintenance

The field definitions correspond to the outputs produced or used by:

- [standardize_cleaned_data.py](scripts/standardize_cleaned_data.py)
- [prepare_gdx_integration.py](scripts/prepare_gdx_integration.py)
- [prepare_vetpop.py](scripts/prepare_vetpop.py)
- [integrate_datasets.py](scripts/integrate_datasets.py)
- [analyze_va_data.py](scripts/analyze_va_data.py)

Original source information is documented in [data_sources.md](docs/data_sources.md).

This dictionary must be updated when column names, calculations, geographic scope, or missing-value handling change. Additional population-rate output variables should be documented once their generating code and actual output files are included in the repository.

#### Data Lifecycle

Our project can be mapped to the Digital Curation Centre’s [Curation Lifecycle Model](https://www.dcc.ac.uk/guidance/curation-lifecycle-model). Documentation, provenance, and preservation accompany the processing stages rather than occurring only after analysis.

| Lifecycle activity | Application to our project |
|---|---|
| Conceptualise | Define the research question, select complementary VA datasets, and assign team responsibilities. |
| Create or receive | Acquire the recipient, expenditure, and population datasets while preserving original files and recording checksums. |
| Appraise and select | Evaluate accuracy, completeness, timeliness, and consistency, including suppression, geographic coverage, and expenditure definitions. |
| Ingest and store | Organize raw data, cleaned data, processed datasets, scripts, documentation, and results in separate folders; store the large VetPop source in Box. |
| Preservation action | Standardize formats and identifiers, prepare source-specific tables, and retain scripts documenting transformations. |
| Access, use, and reuse | Integrate complementary sources and generate analysis tables and visualizations. |
| Transform and reappraise | Revisit earlier stages when quality checks reveal problems and regenerate dependent outputs after corrections. |

The lifecycle is iterative. For example, identifying suppressed recipient counts represented as zero requires returning to cleaning before interpreting the resulting trends. Likewise, discovering incompatible geographic boundaries requires reviewing the integration rules rather than forcing a match.

The [source documentation](docs/data_sources.md), [checksum manifest](data/raw/SHA256SUMS.txt), [processing scripts](scripts/), and [integration QA report](data/processed/integrated/Integration_QA_Summary.csv) provide evidence connecting these stages.

### Machine-Readable Metadata

The [machine-readable metadata](data_dictionary_metadata.jsonld) uses the Schema.org `Dataset` vocabulary in JSON-LD format. It describes the project and its seven source datasets, including titles, contributors or publishers, source locations, temporal and geographic coverage, measured variables, and source-specific rights information.

The project description connects the integrated datasets to their source datasets and identifies the reviewed repository version. Distribution information records the locations and formats of the integrated files. The metadata also documents limitations involving geographic compatibility, recipient suppression, and expenditure definitions.

Source licensing is recorded separately rather than applying one blanket license to all inputs. The metadata should be refreshed after final corrections so that its variables, file locations, hashes, and limitations match the released artifacts.

## 13. Licensing

### Code License

A license for the team’s original project code has not yet been specified in the repository. Before the final release, the contributors must select a license, include its full text in a `LICENSE` file, and update this section to identify and link that license. The source datasets’ licenses do not automatically apply to the team’s Python scripts.

### Data Licenses

#### VA Disability Compensation Recipients by County

The VA metadata for the FY2023, FY2024, and FY2025 recipient datasets declares [CC0 1.0 Universal](https://creativecommons.org/publicdomain/zero/1.0/). We retain dataset titles, fiscal years, publisher information, and source links for provenance and academic citation.

Public availability does not remove the need to respect suppression. Suppressed values should not be reconstructed or represented as observed zeros.

#### Geographic Distribution of VA Expenditures (GDX)

The inspected GDX workbooks do not explicitly declare CC0. We document their reuse using the [VA Copyright Policy](https://department.va.gov/copyright-policy/) and the reports’ identification of VA NCVAS as their producer. We preserve source attribution and distinguish this policy basis from an explicit CC0 designation.

#### VetPop2023 County Data

The inspected VA metadata declares VetPop2023 County Data 9L as CC0 1.0. Source attribution and the VetPop2023 model designation are retained. Redistribution and reuse should preserve documentation explaining that the values are modeled estimates and projections.

#### Integrated Dataset

The integrated datasets combine information from the recipient, GDX, and VetPop sources. Their documentation retains source-specific rights information and identifies the transformations used to create the derived tables.

We do not assign a blanket CC0 designation merely because some inputs use CC0. Any separate license or rights statement adopted for the derived release must be documented explicitly and remain consistent with the source materials.

### Third-Party Software

The workflow uses Python, pandas, NumPy, openpyxl, and Matplotlib. These tools retain their respective licenses and are not relicensed by the team’s project license. Dependencies are listed in [requirements.txt](requirements.txt); the tested versions should be recorded for the final reproducible release.

Official documentation and licensing information are available through:

- [Python](https://docs.python.org/3/license.html)
- [pandas](https://pandas.pydata.org/)
- [NumPy](https://numpy.org/)
- [openpyxl](https://openpyxl.readthedocs.io/)
- [Matplotlib](https://matplotlib.org/)

## References

### Datasets

- U.S. Department of Veterans Affairs, National Center for Veterans Analysis and Statistics. *FY 2023 Disability Compensation Recipients by County* [Dataset]. https://www.data.va.gov/d/5uqy-ph6a
- U.S. Department of Veterans Affairs, National Center for Veterans Analysis and Statistics. *FY 2024 Disability Compensation Recipients by County* [Dataset]. https://www.data.va.gov/d/74ts-jsvb
- U.S. Department of Veterans Affairs, National Center for Veterans Analysis and Statistics. *FY 2025 Disability Compensation Recipients by County* [Dataset]. https://www.data.va.gov/d/95an-zhhy
- U.S. Department of Veterans Affairs, National Center for Veterans Analysis and Statistics. *VetPop2023 County Data, 9L* [Dataset]. https://www.data.va.gov/d/jrjd-qghv
- U.S. Department of Veterans Affairs, National Center for Veterans Analysis and Statistics. *Geographic Distribution of VA Expenditures for Fiscal Year 2023* [Excel workbook]. https://www.va.gov/vetdata/docs/GDX/GDX_FY23.xlsx
- U.S. Department of Veterans Affairs, National Center for Veterans Analysis and Statistics. *Geographic Distribution of VA Expenditures for Fiscal Year 2024* [Excel workbook]. https://www.va.gov/VETDATA/docs/GDX/GDX_FY24.xlsx
- U.S. Department of Veterans Affairs, National Center for Veterans Analysis and Statistics. *Geographic Distribution of VA Expenditures for Fiscal Year 2025* [Excel workbook]. https://www.va.gov/VETDATA/docs/GDX/GDX_FY25.xlsx

### Frameworks and Policies

- Digital Curation Centre. *Curation Lifecycle Model*. https://www.dcc.ac.uk/guidance/curation-lifecycle-model
- U.S. Department of Veterans Affairs. *Copyright Policy*. https://department.va.gov/copyright-policy/
- Creative Commons. *CC0 1.0 Universal*. https://creativecommons.org/publicdomain/zero/1.0/
- Schema.org. *Dataset*. https://schema.org/Dataset

### Software

- Python Software Foundation. *Python documentation*. https://docs.python.org/3/
- The pandas development team. *pandas documentation*. https://pandas.pydata.org/docs/
- NumPy Developers. *NumPy documentation*. https://numpy.org/doc/
- openpyxl contributors. *openpyxl documentation*. https://openpyxl.readthedocs.io/
- Matplotlib Development Team. *Matplotlib documentation*. https://matplotlib.org/stable/
