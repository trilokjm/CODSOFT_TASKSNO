# Task 5 – Web Data Extraction & Analysis

## Project Overview
This project focuses on collecting, extracting, cleaning, and analyzing publicly available book information using Python web scraping techniques.

## Objective
- Extract book details from a website.
- Collect product names, prices, ratings, and availability.
- Store extracted information in CSV format.
- Clean and organize the dataset.
- Perform exploratory data analysis.
- Generate meaningful visualizations.

## Website Used
https://books.toscrape.com/

## Technologies Used
- Python
- Requests
- BeautifulSoup
- Pandas
- Matplotlib
- Seaborn
- OpenPyXL

## Project Structure
- web_scraping.py – Main scraping and analysis program.
- scraped_books.csv – Raw extracted dataset.
- cleaned_books.csv – Processed dataset.
- scraped_books.xlsx – Excel output.
- graphs/ – Generated visualizations.

## Visualizations
1. Book Price Distribution
2. Book Rating Distribution
3. Top 10 Expensive Books
4. Book Price vs Rating
5. Average Price by Rating

## Key Analysis
- Total number of books extracted.
- Average book price.
- Maximum and minimum book prices.
- Distribution of book ratings.

## How to Run

```bash
python -m pip install requests beautifulsoup4 pandas numpy matplotlib seaborn openpyxl
python Task5_Web_Scraping/web_scraping.py
```

## Conclusion
This project demonstrates practical web scraping, data extraction, data cleaning, and exploratory analysis using Python libraries.

**Author:** Trilok J.M.