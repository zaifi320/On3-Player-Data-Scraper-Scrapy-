# 🏈 On3 Player Data Scraper (Scrapy)

This project is a scalable web scraping solution built using **Scrapy** to extract structured player data from the On3 (Rivals) rankings website.

Instead of traditional HTML scraping, this scraper uses the website’s internal **Next.js JSON API** (`_next/data`) to ensure accurate, fast, and reliable data extraction.

---

## 🚀 Features

* Extracts player data across **multiple years (2002–2028)**
* Supports multiple sports (Football, Basketball, Softball)
* Uses **Next.js internal API** for structured data
* Handles nested JSON data efficiently
* Clean and structured output (JSON)
* Scalable scraping logic for large datasets
* Filters out invalid data (e.g., missing age)

---

## 📊 Extracted Data Fields

* Name
* Age
* Sport
* Position
* Height & Weight
* Hometown & State
* High School
* Star Rating & Score
* National / Position / State Rank
* Commitment Status & Date
* Team Information
* Jersey Number
* NIL Value
* Class Year
* Profile URL
* Predictions (Top teams & confidence %)

---

## 🧠 How It Works

1. Extracts **buildId** dynamically from the main page (`__NEXT_DATA__`)
2. Constructs API URLs using:

   ```
   https://www.on3.com/_next/data/{buildId}/rivals/rankings/{rankingType}/{sport}/{year}.json
   ```
3. Iterates through:

   * Years: 2002 → 2028
   * Sports: Football, Basketball, Softball
4. Parses JSON response and extracts structured player data

---

## ⚙️ Installation

```bash
git clone https://github.com/zaifi320/On3-Player-Data-Scraper-Scrapy-.git
cd on3-scraper
pip install scrapy
```

---

## ▶️ Usage

Run the spider:

```bash
scrapy crawl main -o output.json
```

---

## 📁 Output

The scraper generates a structured JSON file:

```json
{
  "name": "Bryce Underwood",
  "age": 18,
  "sport": "Football",
  "position": "QB",
  "height": "6-4",
  "weight": 214,
  "hometown": "Belleville, MI",
  "state": "MI",
  "stars": 5,
  "national_rank": 1,
  "team": "Michigan Wolverines"
}
```

---

## 💡 Key Advantage

This project avoids fragile HTML parsing and instead uses structured JSON data, making it:

* More reliable
* Faster
* Easier to maintain
* Resistant to UI changes

---

## 🛠️ Technologies Used

* Python
* Scrapy
* JSON
* Regex

---

## 📌 Use Cases

* Sports analytics
* Player ranking analysis
* Data science projects
* Market research

---

## ⚠️ Disclaimer

This project is for educational and research purposes only. Please respect the website's terms of service when using this scraper.

---

## 🤝 Contributing

Feel free to fork this project and improve it. Pull requests are welcome!

---

## 📬 Contact

If you have any questions or need help with web scraping projects, feel free to connect.

---
