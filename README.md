# Job Analysis

## Project Overview

This project analyzes student job applications from July to September 2026 to identify recruitment trends, evaluate application conversion rates, and understand employer responsiveness.

The analysis uses Python to transform raw application data into actionable business insights that support recruitment planning and improve the student application experience.

## Project Objectives

- Identify the most effective recruitment sources based on hiring conversion rates.
- Compare hiring performance across different job categories.
- Evaluate the relationship between application completion and shortlisting.
- Compare employer response times for paid and unpaid opportunities.
- Identify data quality issues and provide actionable business recommendations.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Data analysis |
| Pandas | Data cleaning and manipulation |
| Matplotlib | Data visualization |
| SciPy | Statistical analysis |
| CSV | Data storage |
| VS Code | Development environment |

## Dataset Overview

The dataset contains synthetic job application records covering July–September 2026.

| Attribute | Value |
|---|---|
| Original records | 1,206 |
| Cleaned records | 1,200 |
| Total columns | 11 |
| Job categories | 6 |
| Recruitment sources | 5 |
| Dataset type | Synthetic |

### Dataset Features

| Column | Description |
|---|---|
| application_id | Unique application identifier |
| applied_on | Application submission date |
| role_category | Job category |
| work_mode | Remote, hybrid or on-site |
| stipend_inr_month | Monthly stipend in INR |
| source | Application acquisition channel |
| steps_done | Number of completed application steps |
| shortlisted | Shortlisting status |
| interviewed | Interview status |
| hired | Hiring status |
| days_to_first_reply | Days until the first employer response |

## Project Structure

```text
Job-Board-Analysis/
│
├── analysis.py
├── job-board-applications.csv
├── analysis_output.txt
├── source_rates.csv
├── category_rates.csv
├── category_winners.csv
├── completion_rates.csv
├── reply_rates.csv
├── insights.png
├── manager_note.pdf
├── requirements.txt
└── README.md
```

## Data Cleaning and Preprocessing

The following data quality issues were identified and resolved before performing the analysis.

| Data quality issue | Action taken |
|---|---|
| 6 duplicate records | Removed exact duplicates |
| 15 missing source values | Classified as Unknown |
| 9 inconsistent work-mode labels | Standardized category names |
| 234 missing response times after deduplication | Retained as no reply yet |
| Date formatting | Converted to datetime |
| Yes/No values | Converted to Boolean values |

Additional validation checks were performed on:

- Application ID uniqueness.
- Application date ranges.
- Stipend values.
- Application completion steps.
- Negative response times.
- Hiring funnel consistency.

The original dataset remains unchanged.

## Exploratory Data Analysis

### 1. Recruitment Source Performance

The effectiveness of each recruitment source was measured using hires per 100 applications.

**Formula:**

```text
Hiring Conversion Rate = (Total Hires / Total Applications) × 100
```

| Source | Applications | Hires | Conversion Rate |
|---|---:|---:|---:|
| Referral | 121 | 13 | 10.74% |
| Email | 160 | 13 | 8.13% |
| Search | 439 | 25 | 5.69% |
| College | 208 | 7 | 3.37% |
| Social | 257 | 6 | 2.33% |
| Unknown | 15 | 0 | 0.00% |

### Key Findings

- Referral achieved the highest hiring conversion rate at 10.74%.
- Search generated the highest number of hires, with 25 successful applications.
- Social recorded the lowest conversion rate among known recruitment sources.
- Unknown sources were reported separately and excluded from named-source rankings.

### Recruitment Performance by Role Category

| Role Category | Best Source | Applications | Hires | Conversion Rate |
|---|---|---:|---:|---:|
| Software | Email | 44 | 5 | 11.36% |
| Data | Search | 81 | 6 | 7.41% |
| Design | Referral | 13 | 3 | 23.08% |
| Marketing | Referral | 18 | 4 | 22.22% |
| Finance | Search | 34 | 1 | 2.94% |
| Operations | College | 15 | 3 | 20.00% |

Referral performs best overall but leads in only two of the six job categories. Recruitment strategies should therefore consider role-specific performance and sample sizes.

## Data Visualization

The following visualization compares hiring conversion rates across recruitment sources.

![Recruitment Source Performance](insights.png)

The chart highlights the difference between recruitment channel efficiency and application volume.

## 2. Application Completion and Shortlisting

Applications were divided into two groups:

- Complete: Applicants who finished all four application steps.
- Incomplete: Applicants who finished zero to three steps.

| Application Status | Applications | Shortlisted | Shortlisting Rate |
|---|---:|---:|---:|
| Complete | 403 | 195 | 48.39% |
| Incomplete | 797 | 74 | 9.28% |

### Key Findings

- Complete applications achieved a shortlisting rate of 48.39%.
- Incomplete applications achieved a shortlisting rate of 9.28%.
- The absolute difference is 39.10 percentage points.
- Complete applications were approximately 5.21 times as likely to be shortlisted.

This indicates a strong association between application completion and shortlisting success. However, the analysis does not establish causation.

## 3. Paid vs. Unpaid Employer Response Analysis

Applications were categorized based on monthly stipend:

- Paid: Monthly stipend greater than ₹0.
- Unpaid: Monthly stipend equal to ₹0.

| Metric | Paid Roles | Unpaid Roles |
|---|---:|---:|
| Total Applications | 734 | 466 |
| Applications With Replies | 638 | 328 |
| Applications Without Replies | 96 | 138 |
| Average Response Time | 3.22 days | 7.63 days |
| Median Response Time | 3 days | 7 days |
| No-Reply Rate | 13.08% | 29.61% |

### Key Findings

- Paid opportunities have a median response time four days shorter than unpaid opportunities.
- Unpaid opportunities have a 16.53 percentage-point higher no-reply rate.
- Approximately 30% of unpaid applications have not received a recorded response.

The observed differences are substantial enough to justify investigating employer responsiveness.

Missing response times represent applications without a recorded reply, not necessarily applications that will never receive one.

## Statistical Analysis

The project uses exploratory statistical tests to examine differences in employer responsiveness.

| Statistical Test | Purpose |
|---|---|
| Fisher's Exact Test | Compare reply and no-reply proportions |
| Mann–Whitney U Test | Compare response-time distributions |

These tests provide additional evidence about observed differences but assume independent applications and do not establish causal relationships.

## Business Recommendations

### Primary Recommendation

Introduce an employer response-monitoring and reminder system, prioritizing unpaid opportunities.

The system could monitor pending applications, remind employers to respond and identify listings with consistently poor response rates.

### Additional Opportunities

- Improve referral-based recruitment campaigns.
- Optimize recruitment channels for individual job categories.
- Introduce application progress indicators.
- Send reminders to applicants with incomplete submissions.
- Monitor hiring conversion and employer responsiveness monthly.

## Key Performance Indicators

| KPI | Result |
|---|---:|
| Total Cleaned Applications | 1,200 |
| Total Hires | 64 |
| Overall Hiring Rate | 5.33% |
| Total Shortlisted | 269 |
| Overall Shortlisting Rate | 22.42% |
| Best Recruitment Source | Referral |
| Highest Source Conversion Rate | 10.74% |
| Application Completion Rate | 33.58% |
| Overall No-Reply Rate | 19.50% |

## Installation and Setup

### Prerequisites

- Python 3.10 or above
- pip package manager
- VS Code or another Python IDE

### Step 1: Open the Project

Download or clone the repository and navigate to the project directory.

```bash
cd Job-Board-Analysis
```

### Step 2: Create a Virtual Environment

```bash
python -m venv venv
```

Activate the virtual environment on Windows:

```bash
venv\Scripts\activate
```

For macOS or Linux:

```bash
source venv/bin/activate
```

### Step 3: Install Dependencies

```bash
python -m pip install -r requirements.txt
```

Alternatively:

```bash
python -m pip install pandas matplotlib scipy
```

### Step 4: Execute the Analysis

```bash
python analysis.py
```

The script automatically performs data cleaning, validation, statistical analysis and visualization.

## Generated Outputs

| File | Description |
|---|---|
| source_rates.csv | Recruitment source conversion rates |
| category_rates.csv | Source performance by role category |
| category_winners.csv | Best-performing source for each category |
| completion_rates.csv | Application completion and shortlisting results |
| reply_rates.csv | Paid and unpaid response analysis |
| insights.png | Recruitment conversion visualization |
| analysis_output.txt | Saved analytical results |
| manager_note.pdf | Management summary and recommendations |

To regenerate the text output:

```bash
python analysis.py > analysis_output.txt
```

## Project Workflow

```mermaid
flowchart TD
    A[Raw Application Dataset] --> B[Data Exploration]
    B --> C[Data Cleaning]
    C --> D[Data Validation]
    D --> E[Exploratory Data Analysis]
    E --> F[Recruitment Source Analysis]
    E --> G[Application Completion Analysis]
    E --> H[Employer Response Analysis]
    F --> I[Business Insights]
    G --> I
    H --> I
    I --> J[Data Visualization]
    I --> K[Management Report]
```

## Limitations

- The dataset is synthetic and may not represent real-world recruitment behavior.
- Some recruitment source and role-category combinations have small sample sizes.
- Missing source values may affect channel attribution.
- No applicant identifiers are provided to identify repeated applicants.
- No observation cutoff date is provided for pending responses.
- Response-time calculations include only applications with recorded replies.
- Observed relationships do not establish causation.
- The dataset covers only three months.

## Reproducibility

The analysis is designed to be reproducible using the supplied dataset and Python script.

All cleaning rules, calculations and statistical methods are documented in the source code. Running the script regenerates the analytical CSV files and visualization without modifying the original dataset.

## Future Enhancements

- Interactive Streamlit analytics dashboard.
- Recruitment funnel visualization.
- Monthly hiring trend analysis.
- Automated employer response monitoring.
- Predictive application shortlisting models.
- Role-specific recruitment recommendations.

These enhancements are proposed future developments and are not part of the current implementation.

## AI Usage Disclosure

OpenAI ChatGPT was used to assist with:

- Python code generation.
- Data cleaning and validation logic.
- Statistical analysis.
- Data visualization.
- README documentation.
- Initial management report preparation.

The cleaning approach was adapted to the observed duplicate records, missing sources and inconsistent work-mode labels. Missing employer responses were preserved rather than replaced with zero.

The analysis was executed using the supplied synthetic dataset. No external or real personal data was used.

Independent candidate verification and any candidate-made modifications should be documented before submission.

## Dataset Source

[InsiderOne AI – Job Board Applications Dataset](https://www.insiderone.in/work-samples/data/job-board-applications.csv)

## Conclusion

This project demonstrates an end-to-end data analytics workflow, including data preprocessing, exploratory analysis, statistical evaluation, visualization and business reporting.

The findings highlight the effectiveness of referral-based recruitment, the strong relationship between application completion and shortlisting, and significant differences in employer responsiveness between paid and unpaid opportunities.

The results provide actionable insights for improving recruitment efficiency and the student job application experience.

---

**Python | Data Analytics | Pandas | Statistical Analysis | Business Intelligence**
