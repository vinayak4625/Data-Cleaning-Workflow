# Data Cleaning Workflow Program - Project Explanation

## Introduction

The Data Cleaning Workflow Program is a data preprocessing project designed to clean and prepare raw datasets for analysis and machine learning applications. The project demonstrates the importance of data quality and the common techniques used in real-world data cleaning workflows.

---

# Project Workflow

## 1. Importing Libraries

The project imports required Python libraries such as:
- Pandas
- NumPy

These libraries are used for:
- Data handling
- Numerical operations
- Data preprocessing

---

## 2. Creating the Raw Dataset

A sample raw dataset is created containing:
- Missing values
- Duplicate records
- Inconsistent values
- Outliers

The dataset includes columns such as:
- Name
- Age
- Salary
- Department

This simulates real-world imperfect data.

---

## 3. Detecting Missing Values

The project identifies missing values using:
```python id="d8z2wn"
df.isnull().sum()