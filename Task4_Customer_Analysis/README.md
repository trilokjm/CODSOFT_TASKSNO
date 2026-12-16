# Task 4 – Customer Data Analysis

## 1. Project Overview

This project focuses on analyzing customer information to understand purchasing behaviour, identify valuable customer groups, and discover useful business insights using Python.

The analysis uses Pandas, NumPy, Matplotlib, and Seaborn to process customer data, perform segmentation, and create visual reports.

## 2. Objectives

- Analyze customer purchasing behaviour.
- Segment customers based on age and spending patterns.
- Identify high-value customers.
- Analyze customer spending across different cities.
- Generate visual reports.
- Suggest marketing strategies based on customer insights.

## 3. Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- GitHub

## 4. Dataset Description

The dataset contains customer information with the following attributes:

- Customer ID
- Age
- Gender
- City
- Total Purchases
- Total Spend
- Preferred Category
- Last Purchase Days Ago

## 5. Data Analysis

The project performs the following operations:

1. Loading and inspecting customer data.
2. Handling missing values.
3. Removing duplicate records.
4. Creating customer age groups.
5. Segmenting customers into High Value, Regular, and Occasional groups.
6. Calculating city-wise spending.
7. Identifying valuable customer groups.
8. Analyzing preferred product categories.

## 6. Visualizations

The project generates five visualizations:

1. Customer Age Distribution
2. Customer Segmentation
3. City-wise Customer Spending
4. Spending by Preferred Category
5. Average Spending by Age Group

All graphs are saved in the `graphs` folder.

## 7. Customer Segmentation

Customers are classified into three groups:

- **High Value:** Customers with high spending or frequent purchases.
- **Regular:** Customers with moderate spending or purchasing frequency.
- **Occasional:** Customers with relatively low spending and fewer purchases.

## 8. Marketing Recommendations

Based on the analysis, the following strategies are suggested:

1. Offer loyalty rewards to high-value customers.
2. Provide personalized discounts based on preferred categories.
3. Target occasional customers with promotional campaigns.
4. Focus marketing campaigns on high-revenue cities.
5. Use age-group preferences for targeted advertising.

## 9. Project Structure

```text
Task4_Customer_Analysis/
│
├── graphs/
│   ├── age_distribution.png
│   ├── customer_segments.png
│   ├── city_spending.png
│   ├── category_distribution.png
│   └── age_group_spending.png
│
├── customer_analysis.py
├── customer_data.csv
├── analyzed_customer_data.csv
└── README.md
```

## 10. How to Run

Install the required libraries:

```bash
python -m pip install pandas numpy matplotlib seaborn
```

Execute the Python program:

```bash
python Task4_Customer_Analysis/customer_analysis.py
```

## 11. Conclusion

This project demonstrates how customer data analysis can help businesses understand purchasing patterns, identify valuable customers, and develop effective marketing