from datetime import datetime, UTC
import requests
import json
import os

#API configurations from assigment details
TOP_STORIES_URL = "https://hacker-news.firebaseio.com/v0/topstories.json"
ITEM_URL_TEMPLATE = "https://hacker-news.firebaseio.com/v0/item/{id}.json"
HEADERS = {"User-Agent": "TrendPulse/1.0"}
OUTPUT_FILE = "treds.json"

# Case-insensitive keyword categories rule definition
CATEGORY_KEYWORDS = {
    "technology": ["ai","software","tech","code","computer","data","cloud","api","gpu","llm"],
    "worldnews": ["war","government","country","president","election","climate","attack","global"],
    "sports": ["nfl","nba","fifa","sport","game","team","player","league","championship"],
    "science": ["research","study","space","physics","biology","discovery","nasa","genome"],
    "entertainment": ["movie","film","music","netflix","game","book","show","award","streaming"]}

def get_story_category(title: str) -> str or None:
  """Categorizes a story based on keywords in its title."""
  title_lower = title.lower()
  for category, keywords in CATEGORY_KEYWORDS.items():
    for keyword in keywords:
      if keyword in title_lower:
        return category
  return None

def main():
  try:
    response = requests.get(TOP_STORIES_URL, headers=HEADERS, timeout=10)
    response.raise_for_status()
    story_ids = response.json()
  except requests.exceptions.RequestException as e:
    print(f"Error fetching top story IDs: {e}")
    return


  collected_stories = []
  category_counts = {category: 0 for category in CATEGORY_KEYWORDS}

  print("Processing and categorizing live hacker-new streams...")

  for s_id in story_ids:
    if all(count >= 25 for count in category_counts.values()):
      break

    try:
      item_res = requests.get(ITEM_URL_TEMPLATE.format(id=s_id), headers=HEADERS, timeout=10)
      # Corrected: Call raise_for_status() to catch HTTP errors, then check status_code if needed
      item_res.raise_for_status()
      story_data = item_res.json()
    except requests.exceptions.RequestException:
      continue
    if not story_data or story_data.get("type") != "story":
      continue

    title = story_data.get("title", "")
    category = get_story_category(title)
    if category and category_counts[category]<25:
      story_data["category"] = category
      # Corrected: Use datetime.now(UTC) for timezone-aware UTC datetime
      story_data["collected_at"] = datetime.now(UTC).isoformat(timespec='seconds')

      collected_stories.append(story_data)
      category_counts[category] += 1

  os.makedirs("data",exist_ok=True)
  current_date = datetime.now().strftime("%Y-%m-%d")
  output_file = os.path.join("data",f"trends_{current_date}.json")

  try:
    # Corrected: changed output_filepath to output_file
    with open(output_file,"w",encoding="utf-8") as f:
      json.dump(collected_stories,f,ensure_ascii=False,indent=4)
    print(f"Collected {len(collected_stories)} stories. Saved to {output_file}")

  except IOError as e:
    print(f"Error saving to file: {e}")

if __name__ == "__main__":
  main()