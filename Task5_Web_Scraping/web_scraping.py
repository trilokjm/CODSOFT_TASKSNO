
import requests
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os
import time
from bs4 import BeautifulSoup
from urllib.parse import urljoin

# STEP 1: Project configuration

BASE_URL = "https://books.toscrape.com/catalogue/page-{}.html"

OUTPUT_DIR = "Task5_Web_Scraping"
GRAPH_DIR = os.path.join(OUTPUT_DIR, "graphs")

os.makedirs(GRAPH_DIR, exist_ok=True)

headers = {
    "User-Agent": "Mozilla/5.0"
}

all_books = []

# STEP 2: Extract book information

print("STARTING WEB SCRAPING...")

for page in range(1, 51):

    url = BASE_URL.format(page)

    response = requests.get(
        url,
        headers=headers,
        timeout=20
    )

    if response.status_code != 200:
        print("Page failed:", page)
        continue

    soup = BeautifulSoup(response.text, "html.parser")

    books = soup.select("article.product_pod")

    if not books:
        break

    for book in books:

        title = book.h3.a["title"]

        price = book.select_one(
            ".price_color"
        ).get_text(strip=True)

        price = float(
            price.replace("£", "").replace("Â", "")
        )

        rating = book.p.get("class", [""])[1]

        availability = book.select_one(
            ".availability"
        ).get_text(strip=True)

        product_link = urljoin(
            url,
            book.h3.a["href"]
        )

        all_books.append({
            "Title": title,
            "Price": price,
            "Rating": rating,
            "Availability": availability,
            "URL": product_link
        })

    print(f"Page {page} completed")

    time.sleep(0.2)

# STEP 3: Create dataset

df = pd.DataFrame(all_books)

df.to_csv(
    os.path.join(OUTPUT_DIR, "scraped_books.csv"),
    index=False
)

# STEP 4: Clean dataset

df.drop_duplicates(inplace=True)

df.dropna(inplace=True)

df["Price"] = pd.to_numeric(
    df["Price"],
    errors="coerce"
)

df.dropna(subset=["Price"], inplace=True)

df["Rating_Number"] = df["Rating"].map({
    "One": 1,
    "Two": 2,
    "Three": 3,
    "Four": 4,
    "Five": 5
})

df.to_csv(
    os.path.join(OUTPUT_DIR, "cleaned_books.csv"),
    index=False
)

df.to_excel(
    os.path.join(OUTPUT_DIR, "scraped_books.xlsx"),
    index=False
)

# STEP 5: Statistical analysis

print("\nWEB SCRAPING ANALYSIS")

print("Total books:", len(df))

print("Average price:", round(df["Price"].mean(), 2))

print("Maximum price:", df["Price"].max())

print("Minimum price:", df["Price"].min())

print("\nRating Distribution")

print(df["Rating"].value_counts())

# STEP 6: Price distribution

plt.figure(figsize=(9, 5))

sns.histplot(
    df["Price"],
    bins=20,
    kde=True
)

plt.title("Book Price Distribution")
plt.xlabel("Price (£)")
plt.ylabel("Number of Books")

plt.savefig(
    os.path.join(GRAPH_DIR, "price_distribution.png")
)

plt.close()

# STEP 7: Rating distribution

plt.figure(figsize=(8, 5))

sns.countplot(
    data=df,
    x="Rating",
    order=["One", "Two", "Three", "Four", "Five"]
)

plt.title("Book Rating Distribution")
plt.xlabel("Rating")
plt.ylabel("Number of Books")

plt.savefig(
    os.path.join(GRAPH_DIR, "rating_distribution.png")
)

plt.close()

# STEP 8: Highest priced books

top_books = df.nlargest(10, "Price")

plt.figure(figsize=(12, 6))

sns.barplot(
    data=top_books,
    x="Price",
    y="Title"
)

plt.title("Top 10 Expensive Books")

plt.savefig(
    os.path.join(GRAPH_DIR, "top_expensive_books.png"),
    bbox_inches="tight"
)

plt.close()

# STEP 9: Rating versus price

plt.figure(figsize=(8, 5))

sns.scatterplot(
    data=df,
    x="Rating_Number",
    y="Price"
)

plt.title("Book Price vs Rating")
plt.xlabel("Rating")
plt.ylabel("Price (£)")

plt.savefig(
    os.path.join(GRAPH_DIR, "price_vs_rating.png")
)

plt.close()

# STEP 10: Average price by rating

rating_prices = df.groupby(
    "Rating"
)["Price"].mean().reindex(
    ["One", "Two", "Three", "Four", "Five"]
)

plt.figure(figsize=(8, 5))

rating_prices.plot(
    kind="bar",
    title="Average Price by Rating"
)

plt.xlabel("Rating")
plt.ylabel("Average Price (£)")

plt.tight_layout()

plt.savefig(
    os.path.join(GRAPH_DIR, "average_price_by_rating.png")
)

plt.close()

# STEP 11: Final output

print("\nALL GRAPHS SAVED SUCCESSFULLY!")

print("\nTASK 5 COMPLETED SUCCESSFULLY!")
