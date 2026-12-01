# Data & Design

## Target Definition

`default = 1` if `loan_status` is one of:
- Charged Off
- Default
- Does not meet the credit policy. Status: Charged Off

`default = 0` for Fully Paid. All other statuses dropped.

## Right-Censoring Fix

Only 36-month loans issued up to the end of 2015 are kept. This ensures every loan has had time to mature, avoiding right-censoring bias in the default label.

## Time-Based Splits (by `issue_d`)

- **Train**: 2007–2013
- **Validation**: 2014 (tuning and early stopping)
- **Out-of-time Test**: 2015

## Leakage Controls

Only fields known at origination are used. The following post-origination fields are blacklisted in `config.yaml` and a unit test fails if any reach a model:

total_pymnt*, total_rec_*, recoveries, collection_recovery_fee, last_pymnt_*, next_pymnt_d, last_credit_pull_d, last_fico_range_*, out_prncp*, hardship_*, settlement_*, debt_settlement_flag, pymnt_plan.

By default, `grade`, `sub_grade`, and `int_rate` are excluded because they encode Lending Club’s own risk model. A sensitivity check with them included is reported.

## Feature Engineering

- Parse `emp_length` to numeric years
- Convert `earliest_cr_line` to credit history length in months
- FICO range midpoint
- Simple ratios such as `loan_amnt / annual_inc`

Approximately 20–30 interpretable features are retained.
