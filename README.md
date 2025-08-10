# Background and Overview

SellSphere is a global e-commerce retailer offering a wide range of products. While the company collects vast amounts of sales and customer data, it has yet to fully leverage this information for growth and optimization.
This project analyzes sales performance to uncover key insights that drive revenue. The focus areas include:
- **Sales Trends:** Evaluating revenue, order volume, and customer purchasing behavior.
- **Product Category Performance:** Identifying best-selling and underperforming product categories.
- **Market Analysis:** Comparing sales across regions to identify opportunities.

By utilizing data-driven insights, SellSphere aims to enhance sales strategies and improve overall business performance.

An interactive TABLEAU Dashboard can be downloaded [here](https://public.tableau.com/app/profile/youcef.mechkak/viz/SalesKPI_17419725165270/Dashboard)

# Data Structure Overview

## Data Cleaning

The initial dataset was a single spreadsheet containing all sales data. However, it had several issues, including:
- Missing values
- Duplicate entries
- Format inconsistencies

To clean the data, I developed a Python script, which removes duplicates, fills in missing values, and standardizes formatting. The script can be found [here](https://github.com/youcefMchkk/Sales-KPI-Project/blob/main/Data%20Cleaning.py).

## Data Modeling

To improve data organization, I restructured the dataset using a **star schema**, separating it into four spreadsheets for better analysis. The Python script used for data modeling can be found [here](https://github.com/youcefMchkk/Sales-KPI-Project/blob/main/Data%20Modeling.py).

![{675FDD7E-87B5-4684-A04A-3B40C7B448C2}](https://github.com/user-attachments/assets/02d1e76a-e016-4f6e-96fc-b5b2be87394d)



# Executive Summary

![{842917EE-6589-4445-84FE-5E00F09C9697}](https://github.com/user-attachments/assets/3b9d2397-0a46-4908-a7c3-440d03ebdba0)

- **Total Sales for the Month:** $230,423, showing a **7.56% increase** compared to the previous month (PM).
- **Total Profit for the Month:** $48,854, which is **21.2% of total sales** but has **declined by 3.98% vs. PM**.
- Sales have increased, but profits have declined due to a shift towards lower-margin sales.
- The sales line fluctuates but maintains a stable pattern.
- The profit line is relatively flat with minor variations.
- This suggests that revenue is consistent, but profit margins are not improving.

# Insights Deep Dive
## Order Value Distribution:

![{CA305C37-7842-4051-9C03-FA8B67C91F06}](https://github.com/user-attachments/assets/97b6900f-283a-4898-9847-057931246230)

- Most orders are of **low value**, concentrated around **$0 - $500**.
- Very few high-value orders exceed **$1,000**.
- This means that the business relies on high transaction volume rather than large purchases.

## Sales and Profit by Sub-Category:

![{9A94F644-0F78-45CB-9A82-B539789CB5DA}](https://github.com/user-attachments/assets/feb96acb-409c-452b-b949-f0e67d2495f4)

- **Top-performing categories**: Furnishings, Appliances, and Phones have the highest sales.
- **Low-profit categories:** Some categories have high sales but minimal profit (e.g., Phones).
- **Potential focus area:** Optimize pricing or reduce costs in low-margin sub-categories

## Sales by State:

![{57DD480F-18EE-4EE1-8421-057F6FB6C448}](https://github.com/user-attachments/assets/396229e1-0a73-4da3-93ad-2e736e7ce61b)

- **Strongest sales states:** Texas, California, and Florida.
- Some states have significantly lower sales, meaning they may require targeted marketing or better distribution.

## Sales by Age Group and Channel:

![{E88F6E9A-0E5B-439B-9D32-52CF8514A426}](https://github.com/user-attachments/assets/bf55a956-8ee5-4556-a7df-88a8c2625615)

- The **20s and 30s age groups** are the biggest contributors to sales.
- Sales channels (color-coded) show varied engagement across age groups.
- Older age groups (50s and above) contribute very little to total sales.
- Opportunity: More targeted campaigns towards 40s+ groups or reinforce engagement strategies with younger buyers.

# Recommendations
- **Increase profitability** by evaluating discounts, pricing strategies, or supplier costs.
- **Target high-value orders** by upselling or bundling products.
- **Expand in low-performing states** through marketing or distribution strategies.
- **Diversify marketing strategies** for older age groups to boost engagement.
