# Consumer Lending Risk Insights Through Data-Driven Analytics

## Project Overview

This project focuses on analysing consumer lending data to identify applicant characteristics and historical loan patterns associated with payment difficulties.

The objective is to explore repayment behaviour, identify potential risk indicators and derive insights that can support better consumer lending risk assessment.

## Business Problem

Financial institutions need to evaluate applicants' creditworthiness and repayment capacity before approving loans.

This project examines financial, demographic and historical loan information to understand how these factors relate to payment difficulties.

## Datasets

The analysis uses three datasets:

- **Applicants Dataset:** Contains applicant information, financial characteristics and payment difficulty status.
- **Previous Loans Dataset:** Contains historical loan application and contract information.
- **Metadata Dataset:** Provides descriptions of dataset variables.

The datasets are not included in this repository. They must be obtained from the authorised source before running the project.

Expected filenames:

- `credit_risk_applicants.csv`
- `credit_risk_previous_loans.csv`
- `credit_risk_metadata.csv`

## Tools and Technologies

- Python
- Jupyter Notebook
- Pandas
- NumPy
- Matplotlib
- Seaborn
- SciPy

## Project Workflow

1. Data loading and initial inspection
2. Data quality assessment
3. Missing-value and special-value investigation
4. Data cleaning and preparation
5. Univariate analysis
6. Bivariate analysis
7. Multivariate analysis
8. Correlation analysis
9. Statistical hypothesis testing
10. Findings and business recommendations

## Data Cleaning

The project includes a separate Python script, `data_cleaning.py`, which performs the following operations:

- Creates cleaned copies of the original applicant and previous-loan datasets.
- Replaces special employment and date values (`365243`) with missing values.
- Removes two interest-rate columns with extremely high missingness from the previous-loan dataset.
- Saves the cleaned datasets separately.

The script generates:

- `applicants_clean.csv`
- `previous_loans_clean.csv`

The original datasets remain unchanged. The metadata dataset is retained as a reference and is not transformed by the cleaning script.

The EDA notebook also documents and performs the cleaning and preparation steps as part of the full analysis workflow.

## Key Areas of Analysis

- Applicant income, credit amount, annuity and age
- Employment experience and education
- Payment difficulty across demographic and financial groups
- Previous loan rejection history
- External credit score comparisons
- Relationships between income, credit amount and payment difficulty
- Statistical differences and associations between applicant groups

## Statistical Methods

The project uses:

- Welch's Independent Samples t-test
- Chi-square Test of Independence

The tests are selected according to the research questions and variable types. Their assumptions, results and interpretations are documented in the notebook.

## Key Findings

- Applicants experiencing payment difficulties show lower average external credit scores.
- Significant differences are observed in credit amount, annuity and age between applicants with and without payment difficulties.
- Male applicants have a higher observed payment difficulty rate than female applicants.
- Applicants with at least one recorded previous loan rejection have a payment difficulty rate of 10.78%, compared with 7.27% among applicants without a recorded rejection.
- Payment difficulty rates vary across education, occupation and housing categories.

These findings represent associations in the analysed data and do not establish that any individual applicant will default.

## Business Recommendations

- Strengthen creditworthiness assessment using external credit scores.
- Consider income, existing credit obligations and repayment capacity together.
- Use previous loan history as an additional risk indicator.
- Monitor risk patterns across applicant segments.
- Support credit policy decisions with statistical evidence while maintaining fair lending practices.

## Project Deliverables

- Exploratory Data Analysis Jupyter Notebook (`Consumer_Lending_EDA.ipynb`)
- Python Data Cleaning Script (`data_cleaning.py`)
- Consumer Lending Credit Policy Strategy Report (PDF)

## How to Run the Project

1. Clone or download this repository.
2. Obtain the three datasets from their authorised source.
3. Install the required Python libraries using `requirements.txt`.
4. Place the original CSV files in the working directory.
5. Update the dataset paths in `data_cleaning.py` to match your local environment.
6. Run the data cleaning script:

   `python data_cleaning.py`

7. The script generates the two cleaned datasets.
8. Open the EDA notebook using Jupyter Notebook or JupyterLab.
9. Update the dataset paths in the notebook to match your local environment.
10. Run the notebook cells in sequence.

## Disclaimer

This project is intended for educational and analytical purposes. The findings are based on exploratory analysis of the available datasets and should not be used as a standalone credit approval or rejection system.
