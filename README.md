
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


## 2. Contributors

### Celina Saeki

### Monika Saravanakumar

### Manasa Thangappan

### Millie Chu

## 3. Storage and Organization


## 4. Data Description and Profiling

## 4.1 VA Disability Compensation Recipients by County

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

## 4.2 Geographic Distribution of VA Expenditures (GDX)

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

## 4.3 VetPop2023 County Data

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

#### Completeness

#### Timeliness

#### Consistency


## 6. Data Cleaning

### 6.1 VA Disability Compensation Recipients by County

### 6.2 Geographic Distribution of VA Expenditures (GDX)

### 6.3 VetPop2023 County Data


## 7. Data Integration

### Merge Statistics

### Integration Limitations

### Assessment


## 8. Findings

### County-Level Recipient Growth

### County-Level Expenditure Growth

### Relationship Between Recipient and Expenditure Growth

### State-Level Comparisons

### Veteran Population-Adjusted Analysis



## 11. Reproducing the Analysis

### System Requirements

### Step 1: Clone the Repository

### Step 2: Set Up the Python Environment

### Step 3: Download and Verify the Data

### Step 4: Execute the Workflow

### Step 5: Verify Outputs


## 12. Workflow

### Workflow Overview

### Individual Processing Steps

### Workflow Automation


## 13. Metadata and Data Documentation

### Data Dictionary

### Machine-Readable Metadata


## 14. Licensing

### Code License

### Data Licenses

#### VA Disability Compensation Recipients by County

#### Geographic Distribution of VA Expenditures (GDX)

#### VetPop2023 County Data

#### Integrated Dataset

### Third-Party Software
