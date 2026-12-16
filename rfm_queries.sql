 1. Table
CREATE TABLE rfm_data (
  customer_id NUMBER,
  recency NUMBER,
  frequency NUMBER,
  monetary NUMBER(12,2)
);

-- 2. RFM scores
CREATE TABLE rfm_scored AS
SELECT customer_id, recency, frequency, monetary,
  NTILE(5) OVER (ORDER BY recency DESC) AS r_score,
  NTILE(5) OVER (ORDER BY frequency, customer_id) AS f_score,
  NTILE(5) OVER (ORDER BY monetary) AS m_score
FROM rfm_data;

-- 3. Segments
CREATE TABLE rfm_segments AS
SELECT customer_id, recency, frequency, monetary, r_score, f_score, m_score,
  CASE
    WHEN r_score >= 4 AND f_score >= 4 AND m_score >= 4 THEN 'Champions'
    WHEN r_score >= 3 AND f_score >= 3 THEN 'Loyal'
    WHEN r_score >= 4 AND f_score <= 2 THEN 'New / Promising'
    WHEN r_score <= 2 AND f_score >= 4 THEN 'At Risk'
    WHEN r_score <= 2 THEN 'Lost'
    ELSE 'Others'
  END AS segment
FROM rfm_scored;

-- 4. Summary
SELECT segment, COUNT(*) AS customers, ROUND(SUM(monetary)) AS revenue,
  ROUND(SUM(monetary) * 100 / SUM(SUM(monetary)) OVER (), 1) AS revenue_pct
FROM rfm_segments
GROUP BY segment
ORDER BY revenue DESC;