import pandas as pd
import glob

folder_path = r'C:\Users\lizas\PycharmProjects\zda_skript'

all_files = glob.glob(folder_path + "/*.xlsx")

dfs = []

for filename in all_files:
    df = pd.read_excel(filename)
    df['Year'] = pd.to_datetime(df['Date']).dt.year
    df['Month'] = pd.to_datetime(df['Date']).dt.month
    dfs.append(df)

big_df = pd.concat(dfs, ignore_index=True)

big_df.to_excel(folder_path + "/cat_memes_2017_2024_full.xlsx", index=False)

print("Hotovo! Objednocena tabulka ulozena jako cat_memes_2017_2024_full.xlsx")
