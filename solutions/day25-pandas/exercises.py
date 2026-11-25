import sys

import pandas as pd

pd.set_option("display.width", 120)
pd.set_option("display.max_columns", 10)

CSV = "/Users/yashsewpaul/code/30-Days-Of-Python/data/hacker_news.csv"


def one():
    print("1 · read the csv")
    df = pd.read_csv(CSV)
    print(f"  pd.read_csv() -> a DataFrame with {df.shape[0]} rows x {df.shape[1]} columns")


def two():
    print("\n2 · first five rows (df.head())")
    print(pd.read_csv(CSV).head().to_string())


def three():
    print("\n3 · last five rows (df.tail())")
    print(pd.read_csv(CSV).tail().to_string())


def four():
    print("\n4 · the title column as a Series")
    titles = pd.read_csv(CSV)["title"]
    print(f"  type(df['title']) -> {type(titles).__name__}, a Series of {titles.size} titles")
    print(titles.head(3).to_string())


def five():
    print("\n5 · rows and columns")
    df = pd.read_csv(CSV)
    print(f"  df.shape -> {df.shape} ({df.shape[0]} rows, {df.shape[1]} columns)")


def six():
    print("\n5a · titles containing 'python'")
    df = pd.read_csv(CSV)
    py = df[df["title"].str.lower().str.contains("python")]
    print(f"  len(py) = {len(py)} of {len(df)} rows")
    for t in py["title"].head(5):
        print(f"    {t}")
    print(f"    ... and {len(py) - 5} more")
    print(f"  avg points on python rows: {py['num_points'].mean():.2f}")

    print("\n5b · titles containing 'JavaScript'")
    js_exact = df[df["title"].str.contains("JavaScript")]
    js_any = df[df["title"].str.lower().str.contains("javascript")]
    print(f"  exact case 'JavaScript': {len(js_exact)} rows; case-insensitive: {len(js_any)} rows")
    print("  -> str.contains is case-sensitive by default; one extra row was hiding as 'javascript'")
    for t in js_exact["title"].head(5):
        print(f"    {t}")


def seven():
    print("\n6 · exploring the data and making sense of it")
    df = pd.read_csv(CSV)
    print(f"  columns: {list(df.columns)}")
    print(f"  dtypes: {', '.join(f'{c}: {t}' for c, t in df.dtypes.items())}")
    missing = df.isna().sum()
    print(f"  missing values: {missing[missing > 0].to_dict() or 'none'}")
    print(f"  ids unique: {df['id'].is_unique}   (id is a true key)")
    pts, cmts = df["num_points"], df["num_comments"]
    print(f"  num_points : min {pts.min()}, mean {pts.mean():.2f}, median {pts.median():.0f}, max {pts.max()}")
    print(f"  num_comments: mean {cmts.mean():.2f}, max {cmts.max()}  (most-discussed: '{df.loc[cmts.idxmax(), 'title']}')")
    print(f"  0-point posts: {(pts == 0).sum()} of {len(df)} ({(pts == 0).mean() * 100:.1f}%)  -> skewed distribution: mean >> median")
    print(f"  most prolific authors:\n{df['author'].value_counts().head(5).to_string()}")
    df["created_at"] = pd.to_datetime(df["created_at"], format="%m/%d/%Y %H:%M")
    years = df["created_at"].dt.year
    print(f"  posts per year:\n{years.value_counts().sort_index().to_string()}")
    print(f"  avg points per year:\n{df.groupby(years)['num_points'].mean().round(1).to_string()}")


one()
two()
three()
four()
five()
six()
seven()
