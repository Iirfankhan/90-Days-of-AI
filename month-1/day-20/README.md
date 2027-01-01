# Day 20: SQL Window Functions

- Practiced ROW_NUMBER(), RANK(), and DENSE_RANK() on tied student marks in SQLite.
- Used PARTITION BY to rank students within each city and compute city averages without collapsing rows.
- Calculated a running total with SUM() OVER (ORDER BY ...).
- Learned: Window functions keep individual rows intact, unlike GROUP BY.