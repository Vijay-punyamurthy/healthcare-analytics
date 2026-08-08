# Healthcare Readmission Prediction Analytics Project

This repository implements an end-to-end healthcare analytics and machine learning workflow for predicting 30-day hospital readmissions among diabetes patients.

The project uses the Diabetes 130-US Hospitals dataset from the UCI Machine Learning Repository, which contains de-identified hospital encounter records for patients with diabetes over a multi-year period. The workflow covers data acquisition, data quality assessment, cleaning, exploratory analysis, feature engineering, binary target preparation, model training, evaluation, risk stratification, and reporting.

## Project Objective

The business objective is to support healthcare operations and clinical teams with a supervised learning pipeline that flags patients at high risk of 30-day readmission. The predictions can be used for:

- Prioritizing follow-up care after discharge
- Supporting care coordination and discharge planning
- Identifying patients for targeted interventions
- Supporting operational planning and cost avoidance estimates

The target variable is a binary readmission label:

- 1 = readmitted within 30 days
- 0 = not readmitted within 30 days

## Dataset

Primary source:

- UCI Diabetes 130-US Hospitals dataset
- The study uses de-identified hospital encounter and patient-level data for diabetes care episodes

Local files in this repo:

- [diabetes_data/diabetic_data.csv](diabetes_data/diabetic_data.csv) - raw source dataset
- [diabetes_data/diabetic_data_cleaned.csv](diabetes_data/diabetic_data_cleaned.csv) - cleaned and feature-engineered analysis dataset
- [diabetes_data/IDS_mapping.csv](diabetes_data/IDS_mapping.csv) - code mapping/reference information

## Repository Structure

```text
Healthcare_Analysis/
├── Capstone3_Healthcare_Analytics.ipynb   # Main notebook pipeline
├── EXECUTIVE_SUMMARY.txt                   # Business-ready summary output
├── Healthcare_Analysis.pdf                 # Project artifact or report export
├── requirements.txt                        # Python dependencies
├── verify_imports.py                       # Import verification script
├── diabetes_data/
│   ├── diabetic_data.csv                   # Raw data
│   ├── diabetic_data_cleaned.csv           # Cleaned dataset
│   └── IDS_mapping.csv                     # Dataset metadata/code lookup
└── visualizations/
    ├── 01_target_distribution.png
    ├── 02_numeric_distributions.png
    ├── 03_categorical_distributions.png
    ├── 04_numeric_vs_readmission.png
    ├── 05_categorical_vs_readmission.png
    ├── 06_correlation_matrix.png
    ├── 07_model_comparison.png
    ├── 08_confusion_matrices.png
    ├── 09_feature_importance.png
    ├── 10_probability_distribution.png
    ├── 11_risk_stratification.png
    └── 12_FINAL_DASHBOARD.png
```

## Project Workflow

### 1. Environment Setup

The notebook starts with library imports for:

- pandas and numpy for analysis and data transforms
- matplotlib and seaborn for visualizations
- scikit-learn for modeling, preprocessing, metrics, and evaluation

A reproducible dependency list is maintained in [requirements.txt](requirements.txt).

### 2. Data Acquisition and Loading

The project reads the diabetes hospital dataset from the project’s data folder. The analysis assumes that the raw file is placed under the repository root and loaded from the project’s data directory.

The first notebook cells validate the data source, inspect the dimensions, check memory footprint, and preview the first rows.

### 3. Data Quality Assessment

The workflow performs a structured quality review before applying any modeling logic. This includes:

- Duplicate row detection
- Missing value assessment
- Placeholder value scanning for '?' and other commonly used missing markers
- Data type assessment
- Examination of target distribution

This stage is critical in healthcare datasets because inconsistent coding, missing values, and de-identified categories can distort downstream analysis.

### 4. Data Cleaning and Preprocessing

The notebook performs a cleanup pass that aligns with healthcare data engineering best practices:

- Replaces placeholder '?' values with NaN
- Drops non-predictive or overly sparse columns such as encounter IDs, patient identifiers, payer code, weight, and medical specialty fields
- Fills categorical missing fields using domain-aware defaults
- Builds a binary target column named readmitted_binary
- Converts the readmission target into a binary classification problem
- Creates diagnosis category features using ICD-9 grouping rules
- Creates an age_numeric feature from age bands such as [70-80)

The prepared cleaned dataset is saved to [diabetes_data/diabetic_data_cleaned.csv](diabetes_data/diabetic_data_cleaned.csv).

### 5. Exploratory Data Analysis (EDA)

The project explores multiple dimensions of the data:

- Numeric feature distributions
- Categorical feature distributions
- Readmission-rate comparisons by numeric variables
- Readmission-rate comparisons by categorical variables
- Correlation analysis between numeric features and the readmission target

These analyses generate a visual evidence base, including plots for distributions and cross-feature relationships. The visual outputs are stored under [visualizations/](visualizations/).

### 6. Predictive Modeling

The notebook prepares a modeling dataset that includes patient demographic, clinical, utilization, and medication features.

Selected modeling features include:

- Demographic: age_numeric, gender, race
- Clinical: time_in_hospital, num_lab_procedures, num_procedures, num_medications, number_diagnoses, diagnosis categories
- Utilization: number_outpatient, number_emergency, number_inpatient
- Medication: diabetesMed, change, insulin, metformin

The categorical columns are encoded using LabelEncoder before model training. Feature scaling is performed with StandardScaler for logistic regression.

The two main models are:

- Logistic Regression
- Random Forest Classifier

The data is split using stratified train/test sampling to preserve the class balance in the binary target.

### 7. Model Evaluation

The notebook reports evaluation on the held-out test set with metrics such as:

- Accuracy
- Precision
- Recall
- F1 Score
- ROC AUC

The performance comparison is visualized in model comparison charts and stored as image artifacts.

The analysis also produces:

- Confusion matrices for the evaluated models
- Classification reports
- Feature-importance views for the selected model
- Prediction probability histograms

### 8. Business and Risk Stratification Layer

The project translates predictions into risk groups:

- Low Risk
- Medium Risk
- High Risk
- Very High Risk

The risk group results are used to estimate:

- Cost of intervention versus expected savings
- Number of predicted high-risk patients
- Estimated prevented readmissions based on simple business assumptions

The notebook writes these results into the executive summary.

## Key Findings and Outputs

The project’s executive summary identifies the following major themes:

- Overall 30-day readmission rate is approximately 11.16% in the analyzed data
- Age, prior utilization, emergency visits, inpatient count, and diagnosis category are clinically relevant signals
- Random Forest provides the strongest performance by selected metric and is used as the main benchmark
- The evaluation is affected by class imbalance, making metrics like recall and ROC AUC important

The current repository contains an executive summary and the final dashboard artifacts in the visualizations folder.

## Output Artifacts

The following output artifacts are generated or expected from the pipeline:

- [EXECUTIVE_SUMMARY.txt](EXECUTIVE_SUMMARY.txt)
- [diabetes_data/diabetic_data_cleaned.csv](diabetes_data/diabetic_data_cleaned.csv)
- [visualizations/12_FINAL_DASHBOARD.png](visualizations/12_FINAL_DASHBOARD.png)
- 11 additional diagnostic and model visualization files in [visualizations/](visualizations/)

## Dependencies

The project uses the following core libraries:

```text
pandas
numpy
matplotlib
seaborn
scikit-learn
ipykernel
```

The full dependency specification is stored in [requirements.txt](requirements.txt).

## How to Run

1. Create and activate a Python environment.
2. Install the dependencies:

```bash
pip install -r requirements.txt
```

3. Confirm the raw dataset is available:

```text
diabetes_data/diabetic_data.csv
```

4. Open and run the notebook [Capstone3_Healthcare_Analytics.ipynb](Capstone3_Healthcare_Analytics.ipynb) or execute the cells in order.

5. The pipeline will generate the cleaned dataset, visualizations, and summary outputs.

## Usage Notes

- The raw UCI dataset is not always directly downloadable in limited environments, so the project includes manual download guidance in the notebook comments.
- The notebook uses a binary problem formulation for 30-day readmission prediction; this simplifies deployment and evaluation of clinical intervention prioritization.
- The model is a historical predictive model and should be refreshed with contemporary hospital records before any real clinical or operational deployment.

## Business Interpretation

This project is designed to provide evidence for a healthcare readmission prevention program. It goes beyond a conventional classification exercise by connecting measured clinical and utilization patterns to operational risk management.

The main takeaway is not that a machine-learning model alone solves readmission reduction, but that it can support triage, intervention planning, and allocation of post-discharge care resources when used responsibly.

## Conclusion

This repository is a complete healthcare analytics capstone-style project that combines data engineering, EDA, statistical reasoning, prediction modeling, and communication artifacts. The work is organized to be understandable for both technical and business stakeholders and is designed to illustrate a practical healthcare data science pipeline from source data to stakeholder-ready outcomes.
