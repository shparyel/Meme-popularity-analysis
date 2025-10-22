import datetime

import praw
import pandas as pd
import openpyxl
from datetime import datetime, timezone

reddit = praw.Reddit(
    client_id='f9vBJmMEvhVTBwccGa1PxA',
    client_secret='D-DnW4HlKz7BYhXfLTTcTOLvZUez3Q',
    user_agent='CatMemesScraper'
)

subreddit = reddit.subreddit('aww')

years = [2016]

all_posts = []
print("Stahuji vsechny top posty...")
for post in subreddit.top(time_filter='all', limit=10000):
    all_posts.append({
        'Title': post.title,
        'Upvotes': post.score,
        'Author': str(post.author),
        'Date': pd.to_datetime(post.created_utc, unit='s'),
        'Link': f"https://www.reddit.com{post.permalink}"
    })

df_all = pd.DataFrame(all_posts)
df_all['Year'] = df_all['Date'].dt.year

for year in years:
    df_year = df_all[df_all['Year'] == year]
    df_year = df_year.sort_values(by='Upvotes', ascending=False).head(1000)
    output_file = f'cat_memes_top1000_{year}.xlsx'
    df_year.to_excel(output_file, index=False)

    print(f"Hotovo! Soubor pro rok {year} ulozen jako {output_file}")
