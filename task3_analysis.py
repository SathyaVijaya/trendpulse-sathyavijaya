import pandas as pd
import json

# Define the path to the JSON file
json_file_path = 'data/trends_2026-08-28.json'

# Load the JSON data
with open(json_file_path, 'r', encoding='utf-8') as f:
    json_data = json.load(f)

# Convert the JSON data to a pandas DataFrame
df_clean_steps = pd.DataFrame(json_data)

print(f"Loaded {len(df_clean_steps)} stories from {json_file_path}\n")

# --- Cleaning Step 1: Remove duplicates based on 'id' ---
initial_rows = len(df_clean_steps)
df_clean_steps.drop_duplicates(subset=['id'], inplace=True)
print(f"After removing duplicates: {len(df_clean_steps)}")

# --- Cleaning Step 2: Drop rows with missing values in 'id', 'title', or 'score' ---
columns_for_null_check = ['id', 'title', 'score']
df_clean_steps.dropna(subset=columns_for_null_check, inplace=True)
print(f"After removing nulls: {len(df_clean_steps)}")

# --- Cleaning Step 3: Ensure 'score' and 'descendants' are integers ---
# 'score' is already an integer based on info() output
# 'descendants' seems to be the number of comments
# Convert 'descendants' to integer, coercing errors to NaN and then dropping those rows if any
df_clean_steps['descendants'] = pd.to_numeric(df_clean_steps['descendants'], errors='coerce')
df_clean_steps.dropna(subset=['descendants'], inplace=True)
df_clean_steps['descendants'] = df_clean_steps['descendants'].astype(int)

# --- Cleaning Step 4: Remove stories where score is less than 5 ---
df_clean_steps = df_clean_steps[df_clean_steps['score'] >= 5]
print(f"After removing low scores: {len(df_clean_steps)}")

# --- Cleaning Step 5: Strip extra spaces from the 'title' column ---
if 'title' in df_clean_steps.columns:
    df_clean_steps['title'] = df_clean_steps['title'].str.strip()

# --- Final save to CSV ---
csv_output_path = 'data/trends_clean.csv'
df_clean_steps.to_csv(csv_output_path, index=False, encoding='utf-8')

print(f"\nSaved {len(df_clean_steps)} rows to {csv_output_path}")

# --- Display stories per category ---
print("\nStories per category:")
print(df_clean_steps['category'].value_counts().sort_index().to_string())

display(df_clean_steps.head())
# Step 2: Use NumPy to answer specific questions

# What is the mean, median, and standard deviation of score?
score_mean = np.mean(df_analysed['score'])
score_median = np.median(df_analysed['score'])
score_std = np.std(df_analysed['score'])
print(f"\nScore Statistics (NumPy):")
print(f"  Mean score: {score_mean:.2f}")
print(f"  Median score: {score_median:.2f}")
print(f"  Standard deviation of score: {score_std:.2f}")

# What is the highest score and lowest score?
highest_score = np.max(df_analysed['score'])
lowest_score = np.min(df_analysed['score'])
print(f"\nHighest score: {highest_score}")
print(f"Lowest score: {lowest_score}")

# Which category has the most stories?
most_stories_category = df_analysed['category'].value_counts().idxmax()
most_stories_count = df_analysed['category'].value_counts().max()
print(f"\nCategory with the most stories: '{most_stories_category}' with {most_stories_count} stories")

# Which story has the most comments? Print its title and comment count.
# The 'descendants' column represents the number of comments
max_comments_story = df_analysed.loc[df_analysed['descendants'].idxmax()]
most_comments_title = max_comments_story['title']
most_comments_count = max_comments_story['descendants']
print(f"\nStory with the most comments:")
print(f"  Title: '{most_comments_title}'")
print(f"  Comment count: {most_comments_count}")
# Step 3: Add these two new columns to your DataFrame

# Column: engagement = num_comments / (score + 1)
# Using 'descendants' for num_comments
df_analysed['engagement'] = df_analysed['descendants'] / (df_analysed['score'] + 1)

# Column: is_popular = True if score > average score, else False
# Using the average_score calculated in Step 1
df_analysed['is_popular'] = df_analysed['score'] > average_score

print("\nDataFrame with new 'engagement' and 'is_popular' columns:")
display(df_analysed.head())
# Step 4: Save the updated DataFrame to data/trends_analysed.csv

analysed_csv_path = 'data/trends_analysed.csv'
df_analysed.to_csv(analysed_csv_path, index=False, encoding='utf-8')

print(f"\nUpdated DataFrame saved to {analysed_csv_path}")
print("Process complete!")