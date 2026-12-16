# Customer Segmentation using RFM Analysis

Segmented 4,338 online retail customers using RFM (Recency, Frequency, Monetary) analysis.

## Business Problem
An online retailer wants to know which customers are most valuable, so marketing can focus on the right people instead of treating everyone the same.

## What is RFM?
RFM scores each customer on 3 things:
- *Recency*: how recently they bought
- *Frequency*: how often they buy
- *Monetary*: how much they spend

Customers are scored 1 to 5 on each and grouped into segments like Champions, Loyal, At Risk and Lost.

*Tools:* Excel, Python (pandas), SQL (Oracle), Power BI
*Dataset:* Online Retail II (Kaggle), Dec 2010 - Dec 2011

## Process
1. Excel: explored data, country and month pivots
2. Python: cleaned 5.4L rows to 3.97L rows, calculated RFM scores and segments
3. SQL (Oracle): repeated RFM scoring using NTILE and CASE
4. Power BI: dashboard with segments, revenue and customers

## Key Findings
- 22% of customers (Champions) drive about 65% of revenue
- UK contributes about 84% of revenue
- Sales peak in Sep-Nov
- 33% of customers are Lost, but only 10% of revenue

## Recommendations
- Champions: early access, loyalty rewards
- Loyal: bundle offers
- At Risk: personal discount offer
- Lost: one low-cost email campaign
- New: coupon on second order

## Dashboard
![Dashboard](dashboard.png)
