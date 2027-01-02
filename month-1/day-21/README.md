# Day 21: SQL Practice with Python & SQLite

A Jupyter Notebook (`sql_review.ipynb`) demonstrating core SQL concepts—aggregations, `GROUP BY` / `HAVING`, `JOIN`, subqueries, and CTEs—using Python's built-in `sqlite3` module and an in-memory database.

## Overview

The notebook creates two tables (`customers` and `orders`) in memory, defines a `run(query)` helper to print rows line by line, and walks through five SQL tasks followed by a short Q&A recap.

### Sample Dataset

* **customers** (`id`, `name`, `city`): 5 rows across Peshawar, Lahore, and Karachi (Ali, Sara, Irfan, Zara, Omar)
* **orders** (`id`, `customer_id`, `amount`): 8 rows totaling 84,800 (4000, 800, 15000, 2000, 3200, 30000, 800, 9000)

## Queries & Outputs

| # | Goal | Key SQL Feature | Output |
| :--- | :--- | :--- | :--- |
| 1 | Customers with total orders > 10,000 | `GROUP BY`, `HAVING`, `SUM`, `ORDER BY` | `(2, 30800)`, `(1, 19800)`, `(3, 11000)` |
| 2 | Total sales per city (ties broken alphabetically) | `JOIN`, `GROUP BY`, `SUM` | `('Lahore', 30800)`, `('Peshawar', 30800)`, `('Karachi', 3200)` |
| 3 | Orders larger than the average order | Scalar subquery (`AVG`) | `(3, 15000)`, `(6, 30000)`, `(8, 9000)` |
| 4 | Customers who have never placed an order | `NOT IN` subquery | `('Omar',)` |
| 5 | Same as Task 1 with customer names | CTE (`WITH`), `JOIN` | `('Sara', 30800)`, `('Ali', 19800)`, `('Irfan', 11000)` |

## Prerequisites & Running

* **Python 3** with built-in `sqlite3` (no external dependencies required).
* Open `sql_review.ipynb` in Jupyter Notebook, JupyterLab, or VS Code and run cells sequentially from top to bottom (the first cell initializes `db` and `run()`).

## Day 21 Concepts Summary

* **`WHERE` vs. `HAVING`**: `WHERE` filters rows before grouping; `HAVING` filters groups after grouping.
* **`JOIN`**: Combines rows from two tables using a matching column.
* **Subquery**: A query nested inside another query.
* **CTE (Common Table Expression)**: A named temporary result defined with `WITH` to improve readability.