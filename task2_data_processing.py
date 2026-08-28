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