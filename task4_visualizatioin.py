import matplotlib.pyplot as plt
import seaborn as sns
import os
import pandas as pd

# 1 - Setup
# Load data/trends_analysed.csv into a DataFrame
analysed_csv_path = 'data/trends_analysed.csv'
df_analysed = pd.read_csv(analysed_csv_path)

# Create a folder called outputs/ if it doesn't exist
output_dir = 'outputs'
os.makedirs(output_dir, exist_ok=True)
print(f"Loaded {len(df_analysed)} stories from {analysed_csv_path}")
print(f"Output directory '{output_dir}/' ensured.")

# 2 - Chart 1: Top 10 Stories by Score

# Sort by score and get the top 10
top_10_stories = df_analysed.sort_values(by='score', ascending=False).head(10)

# Shorten titles longer than 50 characters
top_10_stories['short_title'] = top_10_stories['title'].apply(lambda x: x[:50] + '...' if len(x) > 50 else x)

fig1, ax1 = plt.subplots(figsize=(10, 6))
sns.barplot(x='score', y='short_title', data=top_10_stories, palette='viridis', ax=ax1)
ax1.set_title('Top 10 Stories by Score')
ax1.set_xlabel('Score')
ax1.set_ylabel('Story Title')
plt.tight_layout()
plt.savefig(os.path.join(output_dir, 'chart1_top_stories.png'))
plt.show()

print(f"Chart 1 saved to {os.path.join(output_dir, 'chart1_top_stories.png')}")

# 3 - Chart 2: Stories per Category

category_counts = df_analysed['category'].value_counts().reset_index()
category_counts.columns = ['category', 'story_count']

fig2, ax2 = plt.subplots(figsize=(10, 6))
sns.barplot(x='category', y='story_count', data=category_counts, palette='Paired', ax=ax2)
ax2.set_title('Number of Stories per Category')
ax2.set_xlabel('Category')
ax2.set_ylabel('Number of Stories')
plt.xticks(rotation=45, ha='right')
plt.tight_layout()
plt.savefig(os.path.join(output_dir, 'chart2_categories.png'))
plt.show()

print(f"Chart 2 saved to {os.path.join(output_dir, 'chart2_categories.png')}")

# 4 - Chart 3: Score vs Comments

fig3, ax3 = plt.subplots(figsize=(10, 6))
sns.scatterplot(x='score', y='descendants', hue='is_popular', data=df_analysed, palette={True: 'green', False: 'red'}, ax=ax3)
ax3.set_title('Score vs Number of Comments (Colored by Popularity)')
ax3.set_xlabel('Score')
ax3.set_ylabel('Number of Comments')
ax3.legend(title='Is Popular')
plt.tight_layout()
plt.savefig(os.path.join(output_dir, 'chart3_scatter.png'))
plt.show()

print(f"Chart 3 saved to {os.path.join(output_dir, 'chart3_scatter.png')}")

# 5 - Combine into a single dashboard figure

fig_dashboard = plt.figure(figsize=(18, 15))

# Subplot for Chart 1 (Top 10 Stories by Score)
ax_dash1 = fig_dashboard.add_subplot(2, 2, 1)
sns.barplot(x='score', y='short_title', data=top_10_stories, palette='viridis', ax=ax_dash1)
ax_dash1.set_title('Top 10 Stories by Score')
ax_dash1.set_xlabel('Score')
ax_dash1.set_ylabel('Story Title')

# Subplot for Chart 2 (Stories per Category)
ax_dash2 = fig_dashboard.add_subplot(2, 2, 2)
sns.barplot(x='category', y='story_count', data=category_counts, palette='Paired', ax=ax_dash2)
ax_dash2.set_title('Number of Stories per Category')
ax_dash2.set_xlabel('Category')
ax_dash2.set_ylabel('Number of Stories')
ax_dash2.tick_params(axis='x', rotation=45)

# Subplot for Chart 3 (Score vs Comments)
ax_dash3 = fig_dashboard.add_subplot(2, 1, 2) # Takes full width in the bottom row
sns.scatterplot(x='score', y='descendants', hue='is_popular', data=df_analysed, palette={True: 'green', False: 'red'}, ax=ax_dash3)
ax_dash3.set_title('Score vs Number of Comments (Colored by Popularity)')
ax_dash3.set_xlabel('Score')
ax_dash3.set_ylabel('Number of Comments')
ax_dash3.legend(title='Is Popular')

plt.suptitle('Hacker News Trends Dashboard', fontsize=20, y=1.02)
plt.tight_layout(rect=[0, 0.03, 1, 0.98]) # Adjust layout to prevent title overlap
plt.savefig(os.path.join(output_dir, 'dashboard.png'))
plt.show()

print(f"Dashboard saved to {os.path.join(output_dir, 'dashboard.png')}")

