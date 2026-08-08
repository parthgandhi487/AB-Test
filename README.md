# A/B Testing Analysis

## 📌 Project Overview

This project demonstrates an end-to-end **A/B testing analysis** designed to evaluate whether a new version of a product experience leads to a statistically significant improvement in user conversion.

The analysis follows a structured experimentation framework — from data validation and exploratory analysis to statistical hypothesis testing and business recommendations.

The project focuses on answering a key business question:

> **Does the new version of the experience perform better than the existing version?**

---

## 🎯 Business Objective

The primary objective is to determine whether users exposed to the **treatment/variant group** have a higher conversion rate than users in the **control group**.

The analysis evaluates:

* Conversion rate
* Difference in conversion between groups
* Statistical significance
* Confidence intervals
* Practical/business significance
* Potential recommendation for product rollout

---

## 🧪 Experiment Design

The experiment consists of two groups:

| Group         | Description                              |
| ------------- | ---------------------------------------- |
| **Control**   | Users exposed to the existing experience |
| **Treatment** | Users exposed to the new experience      |

Users are assigned to one of the two groups, and their conversion behavior is measured.

### Primary Metric

**Conversion Rate**

[
Conversion\ Rate = \frac{Conversions}{Total\ Users}
]

The primary goal is to determine whether the treatment group has a statistically significant improvement in conversion rate compared with the control group.

---

## 🔬 Hypothesis

### Null Hypothesis (H₀)

There is **no difference** in conversion rates between the control and treatment groups.

[
H_0: p_{control} = p_{treatment}
]

### Alternative Hypothesis (H₁)

There is a **difference** in conversion rates between the two groups.

[
H_1: p_{control} \neq p_{treatment}
]

A significance level of:

[
\alpha = 0.05
]

is used for hypothesis testing.

---

## 📊 Analysis Workflow

The project follows the following analytical workflow:

```text
Raw Data
   ↓
Data Cleaning & Validation
   ↓
Exploratory Data Analysis
   ↓
Experiment Quality Checks
   ↓
Conversion Rate Analysis
   ↓
Statistical Hypothesis Testing
   ↓
Confidence Interval Analysis
   ↓
Business Interpretation
   ↓
Final Recommendation
```

---

## 🔍 Key Analysis Areas

### 1. Data Quality Checks

The dataset is examined for:

* Missing values
* Duplicate users
* Invalid observations
* Incorrect group assignments
* Unexpected conversion values
* Sample imbalance

These checks help ensure that the experiment results are reliable before statistical testing.

### 2. Exploratory Data Analysis

The analysis compares:

* Number of users in each group
* Number of conversions
* Conversion rates
* Distribution of relevant variables
* Differences between control and treatment

### 3. Statistical Testing

A statistical hypothesis test is performed to determine whether the observed difference in conversion rates is likely to be caused by the treatment rather than random variation.

The resulting **p-value** is compared against the significance threshold of 0.05.

### 4. Confidence Intervals

Confidence intervals are used to estimate the range of plausible values for the difference in conversion rates.

This provides additional context beyond simply determining whether the result is statistically significant.

---

## 🛠️ Technologies Used

* **Python**
* **Pandas**
* **NumPy**
* **SciPy**
* **Matplotlib**
* **Seaborn**
* **Jupyter Notebook**
* **Statistical Hypothesis Testing**
* **A/B Testing**

---

## 📁 Project Structure

```text
ab-testing-project/
│
├── data/
│   └── dataset.csv
│
├── notebooks/
│   └── ab_testing_analysis.ipynb
│
├── src/
│   └── analysis.py
│
├── README.md
│
└── requirements.txt
```

> The exact structure may vary depending on the implementation of the project.

---

## 📈 Results

The analysis evaluates the performance of the treatment against the control group using both statistical and business perspectives.

Key outputs include:

* Control conversion rate
* Treatment conversion rate
* Absolute conversion uplift
* Relative conversion uplift
* P-value
* Confidence interval
* Statistical significance
* Final business recommendation

### Business Interpretation

The final recommendation considers **both statistical significance and practical significance**.

A statistically significant result does not automatically imply that a change should be deployed. The observed improvement must also be meaningful from a business perspective.

---

## 💡 Key Takeaways

This project demonstrates how A/B testing can be used to:

* Make data-driven product decisions
* Quantify the impact of product changes
* Distinguish real effects from random variation
* Apply statistical hypothesis testing
* Communicate analytical findings to non-technical stakeholders

The project emphasizes that experimentation should combine **statistical rigor with business context**.

---

## 🚀 How to Run

Clone the repository:

```bash
git clone https://github.com/parthgandhi487/AB-Test.git
```

Navigate to the project:

```bash
cd AB-Test
```

Install the required dependencies:

```bash
pip install -r requirements.txt
```

Launch Jupyter Notebook:

```bash
jupyter notebook
```

Open the A/B testing analysis notebook and run the cells sequentially.

---

## 📚 Skills Demonstrated

This project demonstrates practical experience in:

* A/B Testing
* Experiment Design
* Statistical Hypothesis Testing
* Conversion Rate Analysis
* Data Cleaning
* Exploratory Data Analysis
* Python
* SQL/Data Analysis concepts
* Data Visualization
* Business Analytics
* Translating statistical results into business recommendations

---

## 👤 Author

**Parth P Gandhi**

Data & Analytics Professional

[GitHub](https://github.com/parthgandhi487)
