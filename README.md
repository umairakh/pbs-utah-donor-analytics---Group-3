# PBS Utah | Donor Analytics & Predictive Fundraising

**University of Utah — MS Business Analytics Capstone | Fall 2026**  
**Project team:** Asmita Bhandari · Manish Tamang · Umair Akhtar

## Executive summary

PBS Utah has a large donor portfolio and limited capacity for personalized fundraising outreach. Our team developed a reproducible analytics workflow to help the organization understand historical giving, identify promising donor relationships, and prioritize outreach using predicted future giving and donor segments.

We worked with **nine source data files** provided for the project. These sources informed the exploratory analysis and data preparation; the final predictive model used engineered historical giving features. Our work also examined **high-value giving at the $1,000 threshold**, identifying donors who had reached or could potentially reach that level. Importantly, the primary predictive ranking was optimized for **expected giving**, not exclusively for classification at $1,000.

The project delivers a two-stage predictive modeling workflow, FY2026 historical holdout evaluation, RFM segmentation, and FY2027 ranked donor recommendations. **Source data and donor-level outputs are deliberately excluded from this GitHub repository.**

## Business problem and objectives

PBS Utah needs a systematic way to decide **which donors to prioritize** when staff time and outreach resources are constrained. Ranking donors only by their prior-year contributions can miss useful patterns in recency, frequency, and changes in giving.

Our objectives were to:

1. Examine donor behavior across the nine available source files and develop usable analytical features.
2. Identify and evaluate high-value donor opportunities, including donors associated with **$1,000 or more in giving**.
3. Estimate each eligible donor's likelihood of giving and expected gift amount in a future fiscal year.
4. Compare model-based prioritization against a simple prior-year giving ranking on a later, held-out fiscal year.
5. Segment donors by recency, frequency, and monetary value to inform retention, reactivation, and outreach strategies.
6. Produce practical FY2027 prospect rankings and a workbook that fundraising staff can review.

## Data scope and preparation

The project began with **nine source data files**. We reviewed and prepared data for analysis, with particular attention to consistent donor identifiers, historical donation timing, giving totals, and avoiding the use of future information when predicting an earlier outcome.

The modeling workflow constructs donor-level historical giving panels and features. Examples of documented model signals include prior-year, prior-two-year, and prior-three-year gift totals and counts, days since the most recent gift, and historical giving trend. The final model's features should be understood as **historical giving signals**; availability of other source information does not mean every source field was used as a model predictor.

**Data availability:** The nine raw source files, donor-level records, generated rankings, and confidential operational workbooks are not hosted here. Authorized PBS Utah staff should supply approved source data through their own secure environment before attempting to reproduce the workflow.

## Analytical approach

### 1. Exploratory data analysis (EDA)

We explored donation behavior, donor activity, giving distributions, and patterns relevant to high-value giving. The EDA notebook documents the exploratory questions, preparation, and findings.

### 2. Predictive modeling

Our primary modeling approach estimates future giving in two stages:

- **Stage A — Likelihood of giving:** Estimate the probability that an eligible donor will make a gift in the target fiscal year.
- **Stage B — Amount if giving:** Estimate the gift amount conditional on the donor making a contribution.

The outputs are combined into an expected-giving score:

**Expected giving = Probability of donating × Predicted amount if donating**

Eligible donors are ranked by this score. Model development included comparison with alternative approaches and chronological validation to reduce the risk of using future information.

### 3. High-value donor analysis ($1,000+)

We examined donors reaching the **$1,000 giving threshold** as a meaningful prospecting and upgrade use case. The repository includes separate major-donor evaluation and probability-analysis scripts. These analyses supplement the expected-giving ranking; a high expected-giving rank is **not** the same as a calibrated probability of crossing $1,000.

### 4. RFM donor segmentation

We used **Recency, Frequency, and Monetary (RFM)** behavior to group donors into six engagement segments:

- Champions
- Loyal Supporters
- Recent Supporters
- High-Value At Risk
- Lapsed Supporters
- Long-Lapsed Donors

The ranking helps answer **whom to prioritize**; the segment helps guide **how to engage** each donor.

### 5. Historical validation and FY2027 scoring

We assessed rankings against observed giving in the **FY2026 holdout**, then applied the final workflow to produce **FY2027** prioritization outputs. FY2026 observed giving and FY2027 predicted giving are distinct measures and should not be treated as interchangeable.

## Key results and business value

| Result | Finding | Interpretation |
|---|---:|---|
| Eligible FY2027 donors ranked | **144,670** | Portfolio-wide prioritization |
| Priority prospect list | **Top 500** | Actionable shortlist for staff review |
| RFM engagement segments | **6** | Tailored donor engagement strategies |
| FY2026 Top 100 giving captured | **$186,714 model vs. $154,091 baseline** | **+21.2%** using a consistently ordered prior-year baseline |
| FY2026 Top 500 giving captured | **$466,416 model vs. $446,082 baseline** | **+4.6%** over the baseline |
| Champions + High-Value At Risk | **64.4% of historical giving** | Important retention and relationship-management cohorts |

**Interpretation:** The FY2026 comparisons measure the actual giving of donors selected by different rankings. They do **not** establish that model-guided outreach caused incremental donations. The Top 100 result is sensitive to tie-breaking among donors with the same prior-year giving; the consistently ordered baseline is used here. Individual gift forecasts should be treated as estimates, not guaranteed revenue.

### Recommended use by PBS Utah

1. Have fundraising staff review the highest-ranked prospects for relationship context, restrictions, and unusual gifts.
2. Pilot model-guided outreach with a manageable Top 100 cohort before expanding toward Top 500.
3. Use RFM segments to tailor stewardship, renewal, upgrade, and reactivation approaches.
4. Measure actual responses, donations, staff time, and outcomes against an appropriate comparison group.
5. Refresh the data, models, and rankings after new fiscal-year results become available.

## Repository contents

The repository is intended to include the following group deliverables. Actual filenames may vary slightly according to the files uploaded.

```text
.
├── README.md
├── business_problem/
│   └── [Business Problem Statement]
├── notebooks/
│   ├── [EDA notebook].ipynb
│   └── PBS_Utah_Donor_Modeling_Reviewed_Executed.ipynb
├── individual_modeling/
│   ├── build_regression_target_panel.py
│   ├── build_regression_features.py
│   ├── train_regression_models.py
│   ├── tune_regression_models.py
│   ├── evaluate_final_holdout.py
│   ├── build_fy2027_scoring_dataset.py
│   ├── train_fy2027_model.py
│   ├── evaluate_major_donor_upgrades.py
│   └── rfm_analysis/
│       ├── 01_rfm_analysis.py
│       ├── 02_donor_activity_analysis.py
│       ├── 03_donor_segmentation.py
│       ├── 04_compare_rfm_vs_model.py
│       ├── 05_build_client_deliverable.py
│       ├── 06_major_donor_validation.py
│       ├── 07_major_donor_classifier.py
│       ├── 08_calibrate_major_donor_probabilities.py
│       ├── 09_validate_probability_consistency.py
│       └── 10_build_final_client_workbook.py
└── presentation/
    └── [Final presentation].pdf
```

### Modeling scripts (`individual_modeling/`)

| Script | Role in the workflow |
|---|---|
| `build_regression_target_panel.py` | Assemble donor-level fiscal-year outcomes for supervised modeling. |
| `build_regression_features.py` | Engineer historical giving predictors using available prior activity. |
| `train_regression_models.py` | Train and compare candidate giving-prediction approaches. |
| `tune_regression_models.py` | Explore or tune model settings during development. |
| `evaluate_final_holdout.py` | Evaluate the selected model against FY2026 held-out outcomes. |
| `build_fy2027_scoring_dataset.py` | Construct the eligible FY2027 donor-scoring population. |
| `train_fy2027_model.py` | Fit the final forecasting workflow and generate FY2027 scores/rankings. |
| `evaluate_major_donor_upgrades.py` | Examine performance on major-donor / $1,000 upgrade opportunities. |

### RFM and client-deliverable scripts (`individual_modeling/rfm_analysis/`)

| Script | Role in the workflow |
|---|---|
| `01_rfm_analysis.py` | Compute and summarize recency, frequency, and monetary giving behavior. |
| `02_donor_activity_analysis.py` | Analyze donor activity and engagement patterns. |
| `03_donor_segmentation.py` | Assign and summarize the six RFM donor segments. |
| `04_compare_rfm_vs_model.py` | Compare RFM-based insights with model-generated donor priorities. |
| `05_build_client_deliverable.py` | Build an intermediate client-facing analysis deliverable. |
| `06_major_donor_validation.py` | Validate major-donor prospecting results. |
| `07_major_donor_classifier.py` | Explore classification of high-value donor outcomes. |
| `08_calibrate_major_donor_probabilities.py` | Analyze calibration of major-donor probabilities. |
| `09_validate_probability_consistency.py` | Check consistency of probability-related outputs. |
| `10_build_final_client_workbook.py` | Assemble the final FY2027 dashboard and prospect-prioritization workbook. |

The script descriptions summarize their intended functions from the project file names and workflow. The source code remains the authority for exact inputs, output paths, and dependencies.

## Reproducing or refreshing the analysis

The scripts are provided to support future review and reuse, but **this repository is not a standalone runnable dataset**. It requires access to the nine approved source files and any intermediate data generated by upstream preparation steps.

A typical workflow is:

1. Configure a local Python environment and authorized data paths.
2. Prepare the modeling target panel and historical features.
3. Train/compare models and evaluate the FY2026 holdout.
4. Build the FY2027 scoring dataset and generate predictions.
5. Run RFM analysis, donor segmentation, and comparisons.
6. Build the final workbook and review the ranked outputs before outreach.

**Important:** The numbered RFM scripts indicate the project's analysis sequence, but some scripts may be exploratory or optional rather than mandatory dependencies. Before operational use, verify imports, file paths, package versions, and the intended run order against the uploaded source code. A `requirements.txt` and an example configuration file without secrets would be useful additions if the team can verify them.

## Data protection and limitations

- **No project data is included in this repository**, in accordance with the assignment instructions.
- Do not commit raw donor transactions, Passport viewing histories, solicitation records, identifiable ranked donor lists, generated workbooks containing donor identifiers, credentials, or private configuration files.
- Review notebook cell outputs, embedded tables, and charts for sensitive information before publishing.
- Predicted expected giving is an **estimate used for prioritization**, not booked revenue or a promise of future gifts.
- Model performance may change as donor behavior, campaigns, and data quality change. Sponsor review and ongoing evaluation remain necessary.

## Project deliverables for the sponsor

The team prepared a FY2027 Excel prioritization workbook (including a dashboard, Top 500 prospects, segment summaries, validation, and fundraising guidance) and a full ranked donor list. **These donor-level operational outputs are intentionally not published on GitHub** and should be transferred to authorized PBS Utah personnel through an approved private channel.

---

*Prepared as a group capstone handoff for PBS Utah. University of Utah, Fall 2026.*
