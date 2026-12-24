# Day 11: Pandas, load, select and filter

- Loaded the Titanic dataset (891 passengers, 12 columns) with `pd.read_csv` and explored it with `head`, `shape`, `info` and `describe`.
- Selected columns with `[]` and rows with `loc` and `iloc`.
- Filtered rows with conditions joined by `&`, such as first-class passengers under 18 (12 passengers).
- Answered five questions about the data:
  - 38.4% of passengers survived.
  - Class 3 had 491 passengers, class 1 had 216 and class 2 had 184.
  - The average age is 29.70 and the average fare is 32.20.
  - 105 women under 30 survived.
- Noticed missing data: `Age` has 714 values out of 891, `Cabin` has only 204 and `Embarked` has 889. I will clean these on Day 12.
- Mistake: (write one real thing that went wrong, see the note below)
- Learned: a DataFrame is a table, `loc` uses labels while `iloc` uses positions, and each condition needs its own brackets when filtering.