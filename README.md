<div align="center">

# Python Programming Practical Assignment

[![Python](https://img.shields.io/badge/Python-3.12-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![Pandas](https://img.shields.io/badge/Pandas-Data%20Analysis-150458?style=for-the-badge&logo=pandas&logoColor=white)](https://pandas.pydata.org/)
[![Matplotlib](https://img.shields.io/badge/Matplotlib-Visualization-11557C?style=for-the-badge)](https://matplotlib.org/)
[![Status](https://img.shields.io/badge/Completion-10%20%2F%2010%20Programs-2ea44f?style=for-the-badge)](#)

**A unit-wise collection of 10 Python practical programs covering fundamentals, modular design, OOP, file ETL pipelines, and data analytics.**

---

| Student Name | ERP / Roll Number | Assessment Scheme | Total Attempted |
| :---: | :---: | :---: | :---: |
| **Manjeet Kumar** | **RU-25-11746** | **5 Units x 2 Marks (1 Mark each)** | **10 Programs (10 Marks)** |

</div>

---

## Attempted Programs Overview

| Unit | Q# | Program Title | Topics Covered | Source File | Outputs / Modules |
| :--- | :---: | :--- | :--- | :--- | :--- |
| **Unit 1**<br>*Python Fundamentals, Strings & Tuples* | **1.1** | **Menu-Driven Number Theory & Pattern Suite** | `while`, `for`, `if-elif-else`, type casting, `continue`/`pass`/`break` | [`Unit_1/q1_1_number_theory_suite.py`](Unit_1/q1_1_number_theory_suite.py) | Console Suite |
| **Unit 1**<br>*Python Fundamentals, Strings & Tuples* | **1.2** | **Text Forensics & Password Policy Auditor** | String slicing, built-in methods, masking, 5-rule password scoring | [`Unit_1/q1_2_text_forensics_password.py`](Unit_1/q1_2_text_forensics_password.py) | Forensics & Audit Report |
| **Unit 2**<br>*Python Collections, Modules & Functions* | **2.1** | **Modular Retail Inventory & Billing System** | Nested dicts, lists, sets, custom module, `math`, `datetime` | [`Unit_2/q2_1_retail_billing.py`](Unit_2/q2_1_retail_billing.py) | [`Unit_2/billing_utils.py`](Unit_2/billing_utils.py) |
| **Unit 2**<br>*Python Collections, Modules & Functions* | **2.2** | **Functional Data Pipeline & Recursive Toolkit** | Recursion, default/keyword args, scope, `lambda`, `filter()`, `map()` | [`Unit_2/q2_2_functional_recursive_toolkit.py`](Unit_2/q2_2_functional_recursive_toolkit.py) | Interactive Toolkit |
| **Unit 3**<br>*Object-Oriented Programming in Python* | **3.1** | **Multi-Account Banking Application** | Encapsulation (`__balance`), `@classmethod`, `@staticmethod`, CLI | [`Unit_3/q3_1_multi_account_banking.py`](Unit_3/q3_1_multi_account_banking.py) | Interactive Banking CLI |
| **Unit 3**<br>*Object-Oriented Programming in Python* | **3.2** | **University Employee & Payroll System** | Inheritance, method overriding, polymorphism | [`Unit_3/q3_2_university_payroll.py`](Unit_3/q3_2_university_payroll.py) | Payroll Report |
| **Unit 4**<br>*File Handling & Introduction to NumPy* | **4.1** | **Multi-File Log Analyzer & Report Generator** | Context managers (`with`), `r`/`w`/`a` modes, frequency analysis | [`Unit_4/q4_1_log_analyzer.py`](Unit_4/q4_1_log_analyzer.py) | [`server.log`](Unit_4/server.log), [`report.txt`](Unit_4/report.txt), [`audit.txt`](Unit_4/audit.txt) |
| **Unit 4**<br>*File Handling & Introduction to NumPy* | **4.2** | **Structured Data ETL Pipeline (CSV -> JSON & XML)** | `csv`, `json`, `xml.etree.ElementTree`, HTML report generation | [`Unit_4/q4_2_etl_csv_json_xml_html.py`](Unit_4/q4_2_etl_csv_json_xml_html.py) | [`records.csv`](Unit_4/records.csv), [`cleaned_records.json`](Unit_4/cleaned_records.json), [`cleaned_records.xml`](Unit_4/cleaned_records.xml), [`report_table.html`](Unit_4/report_table.html) |
| **Unit 5**<br>*Data Manipulation & Visualization* | **5.1** | **End-to-End Sales Data Cleaning & Aggregation** | Deduplication, NaN imputation, `loc`/`iloc`, `groupby().agg()` | [`Unit_5/q5_1_sales_data_cleaning.py`](Unit_5/q5_1_sales_data_cleaning.py) | Console Analytics |
| **Unit 5**<br>*Data Manipulation & Visualization* | **5.2** | **Multi-Chart Student Performance Report** | Pandas grading + high-DPI Matplotlib Bar, Pie & Histogram | [`Unit_5/q5_2_student_performance_charts.py`](Unit_5/q5_2_student_performance_charts.py) | 3 High-DPI PNG Charts |

---

## Generated Visualizations (Unit 5 - Q5.2)

| Subject Averages (Bar Chart) | Grade Distribution (Pie Chart) | Overall Percentage Distribution (Histogram) |
| :---: | :---: | :---: |
| ![Subject Averages](Unit_5/chart1_subject_averages.png) | ![Grade Distribution](Unit_5/chart2_grade_distribution.png) | ![Percentage Histogram](Unit_5/chart3_percentage_histogram.png) |

---

## Repository Structure

```text
Python-Practical-Manjeet-Kumar-11746/
├── README.md
├── Unit_1/
│   ├── q1_1_number_theory_suite.py
│   └── q1_2_text_forensics_password.py
├── Unit_2/
│   ├── billing_utils.py
│   ├── q2_1_retail_billing.py
│   └── q2_2_functional_recursive_toolkit.py
├── Unit_3/
│   ├── q3_1_multi_account_banking.py
│   └── q3_2_university_payroll.py
├── Unit_4/
│   ├── q4_1_log_analyzer.py
│   ├── q4_2_etl_csv_json_xml_html.py
│   ├── server.log
│   ├── report.txt
│   ├── audit.txt
│   ├── records.csv
│   ├── cleaned_records.json
│   ├── cleaned_records.xml
│   └── report_table.html
└── Unit_5/
    ├── q5_1_sales_data_cleaning.py
    ├── q5_2_student_performance_charts.py
    ├── chart1_subject_averages.png
    ├── chart2_grade_distribution.png
    └── chart3_percentage_histogram.png
```

---

## How to Run

### Prerequisites
- Python 3.10+ (tested on Python 3.12.10)
- Packages for Unit 5:
  ```bash
  pip install numpy pandas matplotlib
  ```

### Running Any Program
```bash
# Unit 1
python Unit_1/q1_1_number_theory_suite.py
python Unit_1/q1_2_text_forensics_password.py

# Unit 2
python Unit_2/q2_1_retail_billing.py
python Unit_2/q2_2_functional_recursive_toolkit.py

# Unit 3
python Unit_3/q3_1_multi_account_banking.py
python Unit_3/q3_2_university_payroll.py

# Unit 4
python Unit_4/q4_1_log_analyzer.py
python Unit_4/q4_2_etl_csv_json_xml_html.py

# Unit 5
python Unit_5/q5_1_sales_data_cleaning.py
python Unit_5/q5_2_student_performance_charts.py
```

---

<div align="center">
  <sub>Submitted by <strong>Manjeet Kumar</strong> (ERP: <code>RU-25-11746</code>)</sub>
</div>
