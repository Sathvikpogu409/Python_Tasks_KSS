#   PROJECT TITLE : IGN - GAME REVIEW ANALYSIS
#   DATASET       : ign.csv
#   DESCRIPTION   : Analyze game review scores, platforms, genres,
#                   yearly trends and editors' choices.
#   TOOLS USED    : Pandas (data), NumPy (calculations),
#                   Matplotlib (visualizations)
#
#   SCENARIOS COVERED:
#   1. Data Loading & Preprocessing
#   2. Average Game Score Trend (Line Graph)
#   3. Top 10 Platforms with High-Rated Games (Bar Chart)
#   4. Top 5 Game Genres (Pie Chart)
#   5. Advanced Review Analysis (Line, Stacked Bar, Histogram)
#
#   HOW TO RUN : Keep main.py and ign.csv in the same folder,
#                then run: python main.py
#   NOTE       : All six graphs are saved in the "graphs" folder.
# ================================================================
# IMPORTS (libraries required for data analysis and visualization)
# ================================================================
import os
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt


# ================================================================
# SETTINGS (change file/folder names here if required)
# ================================================================
CSV_FILE = "ign.csv"
GRAPH_FOLDER = "graphs"

# Create the output folder if it does not already exist.
os.makedirs(GRAPH_FOLDER, exist_ok=True)


# ================================================================
# SCENARIO 1 : DATA LOADING & PREPROCESSING
# ================================================================
"""
Tasks:
1. Load ign.csv using Pandas.
2. Display the first 5 rows, last 5 rows and dataset shape.
3. Remove the unnecessary "Unnamed: 0" column.
4. Check missing values in score, genre and platform.
5. Fill score with its mean and genre with its mode.
6. Convert score to float and release date columns to integers.
"""

print("\n" + "=" * 65)
print("SCENARIO 1 : Data Loading & Preprocessing")
print("=" * 65)

# Read the CSV file into a Pandas DataFrame.
df = pd.read_csv(CSV_FILE)

# Display the requested information before removing any column.
print("\nFirst 5 rows:")
print(df.head())

print("\nLast 5 rows:")
print(df.tail())

print("\nOriginal dataset shape (rows, columns):")
print(df.shape)

# Remove the extra index column only if it exists in this CSV file.
# errors="ignore" prevents an error if the column is already absent.
df.drop(columns=["Unnamed: 0"], errors="ignore", inplace=True)

print("\nColumn names after removing the unnecessary column:")
print(list(df.columns))

# Confirm that all columns required by the assignment are present.
required_columns = [
    "score", "genre", "platform", "release_year",
    "release_month", "release_day", "editors_choice"
]
missing_columns = [column for column in required_columns if column not in df.columns]

if missing_columns:
    raise ValueError(f"Required columns are missing from the CSV: {missing_columns}")

# Check missing values in the three columns named in the question.
print("\nMissing values before handling:")
print(df[["score", "genre", "platform"]].isnull().sum())

# Convert score to numeric first so that its mean is calculated correctly.
df["score"] = pd.to_numeric(df["score"], errors="coerce")

# Replace missing score values with the mean score.
score_mean = df["score"].mean()
if pd.isna(score_mean):
    raise ValueError("The score column has no valid numeric values.")
df["score"] = df["score"].fillna(score_mean)

# Replace missing genre values with the most frequently occurring genre.
genre_mode = df["genre"].mode()
if not genre_mode.empty:
    df["genre"] = df["genre"].fillna(genre_mode.iloc[0])
else:
    raise ValueError("The genre column has no valid value to use as its mode.")

# The assignment asks us to check platform for missing values, but does not
# ask us to fill platform. We therefore leave that column unchanged.
print("\nMissing values after handling score and genre:")
print(df[["score", "genre", "platform"]].isnull().sum())

# Convert the score column to floating-point numbers.
df["score"] = df["score"].astype(float)

# Convert release date fields to numeric values before integer conversion.
# If invalid/missing date values exist, stop with a clear message rather
# than silently replacing real dates with incorrect values.
date_columns = ["release_year", "release_month", "release_day"]
for column in date_columns:
    df[column] = pd.to_numeric(df[column], errors="coerce")
    if df[column].isnull().any():
        raise ValueError(
            f"Column '{column}' contains missing or invalid values; "
            "please review these rows before integer conversion."
        )
    df[column] = df[column].astype(int)

print("\nData types after conversion:")
print(df.dtypes)

print("\nScenario 1 completed successfully.")


# ================================================================
# SCENARIO 2 : LINE GRAPH (AVERAGE SCORE TREND)
# ================================================================
"""
Tasks:
1. Group records by release_year.
2. Calculate the average score for each year.
3. Convert years and average scores into NumPy arrays.
4. Plot and save the line graph.
"""

print("\n" + "=" * 65)
print("SCENARIO 2 : Average Game Score Trend")
print("=" * 65)

# Group all game reviews by release year and calculate each year's mean score.
yearly_average = (
    df.groupby("release_year")["score"]
      .mean()
      .sort_index()
)

print("\nAverage score for each release year:")
print(yearly_average.round(2))

# Convert the grouped Series into NumPy arrays for plotting.
years_array = yearly_average.index.to_numpy()
average_scores_array = yearly_average.to_numpy()

print("\nRelease years as a NumPy array:")
print(years_array)
print("\nAverage scores as a NumPy array:")
print(np.round(average_scores_array, 2))

# Draw the average score trend over time.
plt.figure(figsize=(10, 5))
plt.plot(years_array, average_scores_array, marker="o")
plt.title("Average Game Score Over Years")
plt.xlabel("Release Year")
plt.ylabel("Average Score")
plt.grid(True, alpha=0.3)
plt.tight_layout()

# Save the graph inside the graphs folder before displaying it.
plt.savefig(os.path.join(GRAPH_FOLDER, "avg_score_trend.png"), dpi=300)
plt.show()
plt.close()

# Compare the first and last available years to describe the overall direction.
if len(average_scores_array) >= 2:
    overall_change = average_scores_array[-1] - average_scores_array[0]
    print(f"\nAverage score change from {years_array[0]} to {years_array[-1]}: "
          f"{overall_change:.2f}")
    if overall_change > 0:
        print("Overall direction: Increasing from the first available year to the last.")
    elif overall_change < 0:
        print("Overall direction: Decreasing from the first available year to the last.")
    else:
        print("Overall direction: No net change between the first and last available years.")


# ================================================================
# SCENARIO 3 : FILTERING + BAR CHART (TOP 10 PLATFORMS)
# ================================================================
"""
Tasks:
1. Filter games with score greater than 7.
2. Count high-rated games for each platform.
3. Select the top 10 platforms.
4. Convert platform names and counts into NumPy arrays.
5. Plot and save a bar chart.
"""

print("\n" + "=" * 65)
print("SCENARIO 3 : Top 10 Platforms with High-Rated Games")
print("=" * 65)

# Keep only games whose review score is strictly greater than 7.
high_rated_games = df[df["score"] > 7]

# Count the number of qualifying games for each platform.
platform_counts = high_rated_games["platform"].value_counts().head(10)

print("\nTop 10 platforms by number of games with score > 7:")
print(platform_counts)

# Convert the platform labels and their counts into NumPy arrays.
platform_array = platform_counts.index.to_numpy()
platform_count_array = platform_counts.to_numpy()

print("\nPlatform names as a NumPy array:")
print(platform_array)
print("\nPlatform counts as a NumPy array:")
print(platform_count_array)

# Plot the top 10 platform counts.
plt.figure(figsize=(11, 6))
plt.bar(platform_array, platform_count_array)
plt.title("Top 10 Platforms by High-Rated Games (Score > 7)")
plt.xlabel("Platform")
plt.ylabel("Number of Games")
plt.xticks(rotation=45, ha="right")
plt.tight_layout()

plt.savefig(os.path.join(GRAPH_FOLDER, "top_platforms_bar.png"), dpi=300)
plt.show()
plt.close()

if not platform_counts.empty:
    print("\nPlatform with the most high-rated games:", platform_counts.idxmax())


# ================================================================
# SCENARIO 4 : AGGREGATION + PIE CHART (TOP 5 GENRES)
# ================================================================
"""
Tasks:
1. Count games in each genre.
2. Select the five most common genres.
3. Use genre names as labels and counts as pie values.
4. Display percentage labels and save the pie chart.
"""

print("\n" + "=" * 65)
print("SCENARIO 4 : Game Genre Distribution")
print("=" * 65)

# Count the number of games belonging to each genre.
genre_counts = df["genre"].value_counts().head(5)

print("\nTop 5 genres by number of games:")
print(genre_counts)

# Prepare separate arrays for the pie chart labels and slice sizes.
genre_labels = genre_counts.index.to_numpy()
genre_values = genre_counts.to_numpy()

# Draw the pie chart and show each selected genre's percentage.
plt.figure(figsize=(8, 7))
plt.pie(
    genre_values,
    labels=genre_labels,
    autopct="%1.1f%%",
    startangle=90
)
plt.title("Top 5 Game Genres")
plt.tight_layout()

plt.savefig(os.path.join(GRAPH_FOLDER, "genre_distribution.png"), dpi=300)
plt.show()
plt.close()

if not genre_counts.empty:
    print("\nMost common genre:", genre_counts.idxmax())


# ================================================================
# SCENARIO 5 : ADVANCED ANALYSIS + MULTIPLE GRAPHS
# ================================================================
"""
Tasks:
1. Create score_category using the required score ranges.
2. Convert editors_choice: Y -> 1 and N -> 0.
3. Calculate yearly average-score growth using np.diff().
4. Plot yearly average score as a line graph.
5. Plot score-category counts by year as a stacked bar chart.
6. Plot the score distribution as a histogram.
7. Save all three graphs.
8. Print insights about high scores and editors' choices.
"""

print("\n" + "=" * 65)
print("SCENARIO 5 : Advanced Review Analysis")
print("=" * 65)


# ------------------------------------------------
# PART 1 : FEATURE ENGINEERING
# ------------------------------------------------

# Apply the score rules exactly as written in the assignment:
# score >= 9       -> Excellent
# 7 <= score < 9   -> Good
# score < 7        -> Average
conditions = [
    df["score"] >= 9,
    (df["score"] >= 7) & (df["score"] < 9)
]
category_labels = ["Excellent", "Good"]

# np.select uses the matching label for each condition.
# Any row not matching the first two conditions is classified as Average.
df["score_category"] = np.select(
    conditions,
    category_labels,
    default="Average"
)

# Convert the editors_choice text values into numbers for analysis.
# Y means the editor selected the game; N means the editor did not.
df["editors_choice_numeric"] = df["editors_choice"].map({"Y": 1, "N": 0})

# Check for unexpected values rather than treating them as valid zeros.
if df["editors_choice_numeric"].isnull().any():
    unexpected_values = df.loc[
        df["editors_choice_numeric"].isnull(), "editors_choice"
    ].unique()
    raise ValueError(f"Unexpected editors_choice values found: {unexpected_values}")

df["editors_choice_numeric"] = df["editors_choice_numeric"].astype(int)

print("\nSample rows with the new feature-engineered columns:")
print(df[["score", "score_category", "editors_choice",
          "editors_choice_numeric"]].head())


# ------------------------------------------------
# PART 2 : NUMPY ANALYSIS (YEARLY SCORE GROWTH)
# ------------------------------------------------

# Reuse the yearly average scores calculated in Scenario 2.
# np.diff subtracts each year's average score from the next year's average.
yearly_score_growth = np.diff(average_scores_array)

# Each difference belongs to the later year in the pair.
growth_years = years_array[1:]

print("\nYear-to-year change in average score:")
for year, growth_value in zip(growth_years, yearly_score_growth):
    print(f"{year}: {growth_value:+.3f}")

# Identify the largest positive change, if any positive change exists.
positive_growth_positions = np.where(yearly_score_growth > 0)[0]
if len(positive_growth_positions) > 0:
    best_growth_position = positive_growth_positions[
        np.argmax(yearly_score_growth[positive_growth_positions])
    ]
    print(
        f"\nLargest yearly score increase: {growth_years[best_growth_position]} "
        f"({yearly_score_growth[best_growth_position]:+.3f})"
    )
else:
    print("\nNo positive year-to-year average score growth was found.")


# ------------------------------------------------
# PART 3A : LINE GRAPH (AVERAGE SCORE PER YEAR)
# ------------------------------------------------

# Plot the same yearly average score trend as Scenario 2.
# This second filename is required separately by Scenario 5.
plt.figure(figsize=(10, 5))
plt.plot(years_array, average_scores_array, marker="o", label="Average score")
plt.title("Average Game Score Trend Over Years")
plt.xlabel("Release Year")
plt.ylabel("Average Score")
plt.grid(True, alpha=0.3)
plt.legend()
plt.tight_layout()

plt.savefig(os.path.join(GRAPH_FOLDER, "score_trend.png"), dpi=300)
plt.show()
plt.close()


# ------------------------------------------------
# PART 3B : STACKED BAR CHART (SCORE CATEGORY PER YEAR)
# ------------------------------------------------

# Count how many Average, Good and Excellent games were released each year.
category_by_year = (
    df.groupby(["release_year", "score_category"])
      .size()
      .unstack(fill_value=0)
)

# Keep a consistent category order and add a zero column if a category
# does not occur in the dataset.
category_order = ["Average", "Good", "Excellent"]
category_by_year = category_by_year.reindex(
    columns=category_order, fill_value=0
)

print("\nScore-category counts by release year:")
print(category_by_year)

# Plot one stacked bar for every year, with each category as a layer.
category_by_year.plot(
    kind="bar",
    stacked=True,
    figsize=(12, 6)
)
plt.title("Score Category Distribution per Year")
plt.xlabel("Release Year")
plt.ylabel("Number of Games")
plt.xticks(rotation=45, ha="right")
plt.legend(title="Score Category")
plt.tight_layout()

plt.savefig(os.path.join(GRAPH_FOLDER, "score_category_stacked.png"), dpi=300)
plt.show()
plt.close()


# ------------------------------------------------
# PART 3C : HISTOGRAM (SCORE DISTRIBUTION)
# ------------------------------------------------

# A histogram groups scores into ranges (bins) to show their distribution.
plt.figure(figsize=(9, 5))
plt.hist(df["score"], bins=20, edgecolor="black")
plt.title("Distribution of Game Review Scores")
plt.xlabel("Score")
plt.ylabel("Frequency")
plt.tight_layout()

plt.savefig(os.path.join(GRAPH_FOLDER, "score_distribution.png"), dpi=300)
plt.show()
plt.close()


# ------------------------------------------------
# PART 4 : INSIGHTS AND INTERPRETATION
# ------------------------------------------------

# Find the year with the highest average score.
highest_average_year = yearly_average.idxmax()
highest_average_score = yearly_average.max()

print("\nYear with the highest average game score:")
print(f"{highest_average_year}: {highest_average_score:.2f}")

# Compare the average score in the first and last available years.
if len(yearly_average) >= 2:
    first_year = yearly_average.index[0]
    last_year = yearly_average.index[-1]
    first_year_average = yearly_average.iloc[0]
    last_year_average = yearly_average.iloc[-1]

    print("\nAverage score comparison:")
    print(f"{first_year}: {first_year_average:.2f}")
    print(f"{last_year}: {last_year_average:.2f}")

    if last_year_average > first_year_average:
        print("The average score is higher in the last available year.")
    elif last_year_average < first_year_average:
        print("The average score is lower in the last available year.")
    else:
        print("The first and last available years have the same average score.")

# Calculate the yearly share of Excellent games to check how the proportion
# of high-scoring games changes over time.
excellent_share_by_year = (
    df.assign(is_excellent=(df["score_category"] == "Excellent"))
      .groupby("release_year")["is_excellent"]
      .mean() * 100
)

print("\nPercentage of Excellent games by year:")
print(excellent_share_by_year.round(2))

if len(excellent_share_by_year) >= 2:
    first_excellent_share = excellent_share_by_year.iloc[0]
    last_excellent_share = excellent_share_by_year.iloc[-1]
    print(
        f"Excellent-game share: {first_excellent_share:.2f}% "
        f"({excellent_share_by_year.index[0]}) -> "
        f"{last_excellent_share:.2f}% "
        f"({excellent_share_by_year.index[-1]})"
    )

    if last_excellent_share > first_excellent_share:
        print("The Excellent-game share is higher in the last available year.")
    elif last_excellent_share < first_excellent_share:
        print("The Excellent-game share is lower in the last available year.")
    else:
        print("The Excellent-game share is unchanged between the first and last years.")

# Compare scores for games selected and not selected by editors.
editor_score_summary = df.groupby("editors_choice")["score"].agg(
    ["count", "mean", "median"]
)

print("\nReview score summary by editors' choice:")
print(editor_score_summary.round(2))

# Pearson correlation measures the linear association between the numeric
# editor-choice flag (1 or 0) and the review score. It does not prove causation.
editor_score_correlation = df["editors_choice_numeric"].corr(df["score"])
print(f"\nCorrelation between editors' choice and score: "
      f"{editor_score_correlation:.3f}")

# Also compare the percentage of Excellent games among Y and N records.
excellent_rate_by_editor = (
    df.assign(is_excellent=(df["score_category"] == "Excellent"))
      .groupby("editors_choice")["is_excellent"]
      .mean() * 100
)

print("\nExcellent-game percentage by editors' choice:")
print(excellent_rate_by_editor.round(2))

print("\nFINAL CONCLUSION:")
print(
    "The analysis above summarizes yearly review-score trends, "
    "score-category counts, score distribution and the relationship "
    "between editors' choices and review scores. Use the printed values "
    "and saved graphs to describe the patterns observed in this dataset."
)
