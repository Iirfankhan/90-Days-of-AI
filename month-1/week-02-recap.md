# Week 2 recap (days 8 to 14)

| Day | Topic | What I built |
| --- | --- | --- |
| 8 | Comprehensions, virtual environments | Comprehension practice, requirements.txt |
| 9 | NumPy basics | Arrays, indexing, speed test |
| 10 | Broadcasting and statistics | Student marks analyzer |
| 11 | Pandas basics | Titanic exploration |
| 12 | Data cleaning | Missing values, duplicates, types |
| 13 | Group by, merge, pivot | Sales summary |
| 14 | Dates, text, review | Reusable cleaning script |

## What I understand well
- Joining tables with merge and understanding how inner joins drop unmatched rows while left joins keep all rows from the left table.
- Using groupby with aggregations like sum, mean, and count, plus building pivot tables to summarize data across two categories.
- Cleaning messy data with pandas: handling missing values, removing duplicates, converting types with errors='coerce', and using .str methods to split and extract text.

## What I need to practice again
- Remembering when to use axis=1 versus axis=0 in NumPy and pandas, plus writing nested np.where conditions cleanly without syntax hiccups.
- Writing regular expressions for .str.extract from memory instead of having to look up the pattern each time.
- Re-typing and reviewing the Python basics from days 5 to 7 to keep everything sharp.

## Biggest mistakes
- Months in the Day 13 pivot table showed up alphabetically (Feb, Jan, Mar) instead of chronologically, so I had to reorder the columns explicitly.
- Leaving extra whitespace behind when extracting Title from Name in the Titanic dataset on Day 14 by missing spaces around the comma or forgetting .str.strip().