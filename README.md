# WeGetAnyStock Product Scraper & Cleaner

## Overview
This project scrapes product data from [WeGetAnyStock](https://www.wegetanystock.com/), cleans it using Python, detects brands, identifies multipacks, generates SEO-friendly slugs, and previews the results in a simple React UI.

---

## Project Structure
weget-stock-test/
│
├── scraper/ # Python scripts
│ ├── scrape_products.py
│ ├── clean_products.py
│ ├── brands.py
│ ├── products_raw.json
│ └── products_cleaned.json
│
├── react-ui/ # React frontend
│ ├── src/
│ │ ├── App.js
│ │ └── products_cleaned.json
│ └── package.json
│
└── README.md

yaml
Copy code

---

## Requirements
- Python 3.x
- Node.js + npm

---

## How to Run

### 1️⃣ Scrape Products
```bash
cd scraper
pip install requests beautifulsoup4
python scrape_products.py
2️⃣ Clean Data
bash
Copy code
python clean_products.py
3️⃣ Run React UI
bash
Copy code
cd ../react-ui
npm install
npm start
Open browser → http://localhost:3000 to view cleaned data.

Features
Scrape 50–100 products

Clean product names, units, prices

Detect brand from a predefined list

Detect multipacks (e.g., 6x250ml)

Generate SEO-friendly slugs

Preview in React table

yaml
Copy code
