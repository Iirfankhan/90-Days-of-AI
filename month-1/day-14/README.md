# Day 14: Dates, text columns and a reusable cleaning script

- Extracted year, month and weekday from dates and calculated date differences.
- Used .str tools to split, extract, search and measure text on the Titanic dataset, creating Surname and Title columns, checking counts with value_counts(), and calculating survival rates by title with groupby (confirming Mr is the largest group at 517 passengers with a low survival rate).
- Wrote cleaning.py, a reusable set of functions that cleans text, dates, numbers and missing values.
- Mistake: Forgetting .str.strip() or missing whitespace around the comma when extracting Title from Name, which leaves extra leading spaces in the extracted strings.
- Learned: cleaning steps belong in small functions, so I can reuse them on any dataset.