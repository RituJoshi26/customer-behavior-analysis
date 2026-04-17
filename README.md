Customer Shopping Behavior Analysis
📌 Overview

This project analyzes customer shopping behavior to uncover spending patterns, customer segments, and product preferences. The goal is to derive actionable business insights using data analysis, database integration, and visualization.

The workflow includes:

Data cleaning and preprocessing
Feature engineering
Database storage (PostgreSQL)
Interactive dashboard creation (Power BI)
📂 Dataset
Total Records: 3,900+
Features: 18 columns
Includes:
Customer demographics (Age, Gender, Location)
Purchase details (Item, Category, Amount)
Behavioral data (Frequency, Subscription, Ratings)
⚙️ Tech Stack
Python (Pandas, NumPy)
SQLAlchemy
PostgreSQL
Power BI
VS Code / Jupyter Notebook
🔄 Data Processing Steps
1. Data Cleaning
Handled missing values in Review Rating using median by category
Standardized column names (snake_case)
2. Feature Engineering
Created age_group using quantile-based binning
Converted purchase frequency into numeric days
Removed unnecessary columns
3. Database Integration
Loaded cleaned dataset into PostgreSQL using SQLAlchemy
📊 Key Insights
👨 Male customers generated significantly higher revenue than female customers
🚚 Express shipping users showed slightly higher spending behavior
🧑‍🤝‍🧑 80% of customers are loyal customers
🎯 Young adults contributed the highest revenue
💳 Non-subscribers dominate customer base but show potential for conversion
📈 Power BI Dashboard

The dashboard provides:

KPI metrics (Total Customers, Avg Purchase, Ratings)
Revenue breakdown by category and demographics
Customer segmentation analysis
Interactive filters for deep insights
💡 Business Recommendations
Increase subscription conversions with targeted offers
Introduce loyalty programs to retain repeat customers
Optimize discount strategies to maintain profit margins
Focus marketing on high-value customer segments
