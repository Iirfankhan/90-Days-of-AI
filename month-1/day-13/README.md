# Day 13: Group by, merge and pivot

- Built three tables (orders, products, customers) and joined them with merge.
- Compared inner and left joins: the inner join dropped an order from an unknown customer.
- Calculated revenue by product, city, month and customer with groupby.
- Built a pivot table of revenue by city and month and reordered the months chronologically (Jan, Feb, Mar).
- Mistake: Months in the pivot table appeared alphabetically (Feb, Jan, Mar) instead of chronologically, and I had to explicitly reorder the columns.
- Learned: The join type decides which rows survive, and groupby plus an aggregation answers "how much per ..." questions.