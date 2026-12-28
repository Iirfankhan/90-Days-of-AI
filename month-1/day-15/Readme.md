# Day 15: Matplotlib

- Drew line, bar, histogram and scatter charts, with titles, labels and units.
- Used `fig, ax = plt.subplots()` and saved charts as PNG files.
- Charted the Titanic data: passengers by class, age spread, survival by sex.
- Mistake: Hit a `TypeError` from leaving `...` inside `ax.plot(...)`, a `NameError` from referencing `df` before loading it, and a `FileNotFoundError` from calling `pd.read_csv("titanic.csv")` without the file in the working directory.
- Learned: choose the chart by the question, and always label it.

![Survival by sex](survival_by_sex.png)
