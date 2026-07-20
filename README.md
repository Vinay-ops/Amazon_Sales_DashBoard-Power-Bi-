# 📊 Amazon Sales Dashboard - Power BI & Python

[![Power BI](https://img.shields.io/badge/Power_BI-F2C811?style=for-the-badge&logo=powerbi&logoColor=black)]()
[![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)]()
[![Pandas](https://img.shields.io/badge/Pandas-150458?style=for-the-badge&logo=pandas&logoColor=white)]()
[![NumPy](https://img.shields.io/badge/Numpy-777BB4?style=for-the-badge&logo=numpy&logoColor=white)]()

A professional and data-driven business intelligence project that transforms raw Amazon sales data into a clean, insightful, and interactive Power BI dashboard. This project focuses on preparing, analyzing, and visualizing sales performance across multiple dimensions such as order status, shipment behavior, region, category, and fulfillment channels.

## 📑 Table of Contents
- [Project Overview](#-project-overview)
- [Objectives](#-objectives)
- [Key Features](#-key-features)
- [Dataset Summary](#-dataset-summary)
- [Tech Stack](#-tech-stack)
- [Project Structure](#-project-structure)
- [Workflow](#-workflow)
- [Data Cleaning Highlights](#-data-cleaning-highlights)
- [Dashboard Use Cases](#-dashboard-use-cases)
- [Setup Instructions](#-setup-instructions)
- [How to Use](#-how-to-use)
- [Potential Enhancements](#-potential-enhancements)
- [Conclusion](#-conclusion)
- [Author](#-author)

---

## 🚀 Project Overview

This repository provides an end-to-end data analytics workflow, from raw data ingestion to interactive visualization. It contains:
- A cleaned and enriched sales dataset ready for enterprise dashboard use.
- A robust **Python data cleaning script** for preprocessing and feature engineering.
- A **Power BI dashboard design workflow** for business reporting and high-level decision-making.

The primary goal is to provide a clear understanding of sales trends, operational performance, and customer order behavior through rich visual analytics.

## 🎯 Objectives

The project aims to:
- **Clean and standardize** raw Amazon sales data efficiently.
- **Prepare and structure** the dataset for optimal Power BI visualization.
- **Derive actionable business insights** from order and shipment data.
- **Build an interactive, dynamic dashboard** for better sales monitoring.
- **Empower data-driven decision-making** for e-commerce operations and strategy.

## ✨ Key Features

- **Automated Data Cleaning**: Handling of missing values, anomalies, and duplicates.
- **Geographic Standardization**: Uniform formatting for city, state, and country names.
- **Status Categorization**: Simplified and grouped order statuses for high-level reporting.
- **Time-Series Feature Engineering**: Extraction of granular date features such as month, year, day, and quarter.
- **Ready-to-Use Dataset**: Optimized `.csv` output for seamless integration with Power BI.
- **Insight-Oriented Structure**: Dashboard layout designed specifically for business KPI analysis.

## 📦 Dataset Summary

The dataset encompasses critical e-commerce fields:
- **Order Details**: Order ID, Date, Order Status
- **Logistics**: Fulfillment Type, Sales Channel, Shipping Service Level
- **Product Info**: Product Category, Style, Quantity
- **Financials**: Currency, Sale Amount
- **Geography**: Shipment City, State, Country
- **Customer Type**: B2B indicator

## 🛠️ Tech Stack

### Data Processing & Cleaning
- **Python**: Core programming language for data manipulation.
- **Pandas**: Advanced data structuring and cleaning.
- **NumPy**: Numerical operations and array handling.

### Visualization & Dashboarding
- **Microsoft Power BI**: Primary BI tool for building the interactive dashboard.
- **Power Query**: For any additional in-tool data transformations.
- **DAX (Data Analysis Expressions)**: For calculating complex, dynamic metrics.

### Version Control & Project Management
- **Git & GitHub**: Source code management and repository hosting.

## 📁 Project Structure

```text
Amazon_Sales_DashBoard-Power-Bi-
├── Amazon_Final_Cleaned.csv    # The processed dataset ready for visualization
├── DataCleaning.py             # Python script for ETL and data preparation
└── README.md                   # Project documentation
```

## 🔄 Workflow

1. **Data Ingestion**: Load the raw sales data into a Pandas DataFrame in Python.
2. **Data Cleansing**: Standardize missing, null, or inconsistent values.
3. **Feature Engineering**: Transform data by creating meaningful time and status features.
4. **Data Export**: Export the transformed, clean dataset as a CSV file.
5. **Visualization**: Import the data into Power BI to build visuals and KPI-based reports.

## 🧹 Data Cleaning Highlights

The `DataCleaning.py` script performs several vital preprocessing steps, including:
- Loading the dataset from CSV and viewing structure/summary statistics.
- Identifying and handling missing values and duplicate records.
- Filling missing shipment details with logical default values.
- Standardizing order statuses into grouped, manageable categories.
- Converting date fields into proper, standardized `datetime` formats.
- Creating derived temporal columns:
  - Month Name & Month Number
  - Year
  - Day
  - Quarter

## 📈 Dashboard Use Cases

This dashboard is designed to answer critical business questions, such as:
- *Which months exhibit the highest sales volume?*
- *What is the distribution of different order statuses (e.g., Shipped, Cancelled)?*
- *Which geographic regions contribute the most to total revenue?*
- *How do different fulfillment channels perform against each other?*
- *What is the ratio of cancelled vs. delivered vs. in-transit orders?*

## ⚙️ Setup Instructions

### Prerequisites
- **Python 3.x** installed on your machine.
- **Power BI Desktop** (available for Windows).
- Python libraries: `pandas`, `numpy`.

### Install Dependencies

```bash
pip install pandas numpy
```

### Run the Data Cleaning Script

Execute the following command in your terminal to process the raw data:

```bash
python DataCleaning.py
```

## 💡 How to Use

1. Run the Python script to generate the `Amazon_Final_Cleaned.csv` file.
2. Open **Power BI Desktop**.
3. Import the `Amazon_Final_Cleaned.csv` file using the "Get Data" feature.
4. Open **Power Query** to review or perform any additional localized transformations.
5. Create charts, slicers, and KPI cards to design your customized dashboard.
6. Connect insights directly to business objectives like revenue monitoring, order tracking, and shipment analysis.

## 🚀 Potential Enhancements

Future iterations of this project could include:
- Integrating advanced DAX measures for ROI and growth analysis (e.g., MoM/YoY comparisons).
- Implementing interactive drill-through pages for granular product-level analysis.
- Incorporating predictive sales trend forecasting using machine learning or Power BI's built-in AI tools.
- Adding customer segmentation insights (e.g., B2B vs B2C performance).
- Publishing the interactive dashboard to Power BI Service for organizational sharing.

## 🏁 Conclusion

This project demonstrates a complete, professional workflow from raw e-commerce data ingestion to a business-friendly BI experience. By combining Python-based data preparation with Power BI's powerful analytics capabilities, it delivers a polished and highly practical reporting solution for modern e-commerce operations.

## ✍️ Author

Developed as a data analytics and BI project focused on Amazon sales data visualization, data preprocessing, and business reporting.
