# Catalog Scraper Mini Project

## Purpose
This project is a web scraper that extracts product data from an e-commerce test site (https://webscraper.io/test-sites/e-commerce/static). It performs multi-page crawling to discover categories and subcategories, follows pagination, and scrapes detailed product information.

## Features
- Discovers site structure (categories and subcategories)
- Handles paginated product listings
- Scrapes individual product detail pages
- Extracts and cleans data: category, subcategory, title, price, URLs, description, reviews, specs
- Deduplicates products
- Outputs structured CSV files

## Setup Instructions
1. Ensure Python 3.11+ is installed
2. Install uv: `pip install uv`
3. Clone or download the project
4. Run `uv sync` to install dependencies

## Run Instructions
Execute the scraper with: `uv run catalog-scraper`

This will start the scraping process and generate the output CSV files in the `data/` directory.

## Branch Workflow
- `main`: Production-ready code
- `dev`: Development branch for integration
- Feature branches: `feature/catalog-navigation`, `feature/product-details`
- Fix branches: `fix/url-resolution`, `fix/deduplication`

Workflow:
1. Create feature branches from `dev`
2. Develop and test features
3. Merge features into `dev`
4. Create fix branches from `dev` for bug fixes
5. Merge fixes into `dev`
6. Merge `dev` into `main` after thorough testing

## Assumptions
- The target website structure remains consistent with the test site
- Internet connection is available for scraping
- No rate limiting or anti-scraping measures are enforced
- Products have unique identifiers for deduplication

## Limitations
- Only scrapes the specified test site
- Does not handle dynamic content (JavaScript-rendered)
- Limited error recovery for network issues
- Assumes English language content
- No parallel processing for simplicity
