# Day 12: Missing values, duplicates and data types

- Counted missing values and duplicates in the Titanic dataset to see what needed fixing before modeling.
- Filled missing Age values with the median, filled Embarked with the mode, and dropped the Cabin column since 77% of it was empty.
- Cleaned a messy sample dataset: removed duplicates, trimmed and normalized text columns, converted age and dates to proper types, coerced bad entries (like "N/A" and "bad date") instead of letting them crash, filled missing numbers and cities, and dropped rows with no name.
- Mistake: Originally tried using inplace=True on a single column in pandas 3, which no longer works reliably, so I switched to reassigning the column directly.
- Learned: Decide how to handle missing data intentionally based on what each column represents, and always fix data types before running calculations or comparisons.