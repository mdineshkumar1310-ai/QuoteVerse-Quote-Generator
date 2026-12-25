# QuoteVerse: Quote Generator with History

*Daily Inspiration, One Quote at a Time.*

A Flask web app that fetches random quotes, shows them on a glass-style page and keeps a history in SQLite.

## Features
- Random quote on page load and on **New Quote**
- Copy to clipboard and loading animation
- Latest 10 quotes, with no duplicates, kept after restarts
- Friendly messages and saved-quote fallback when the API is down
- Responsive layout

## Technologies
Python, Flask, requests, SQLite, HTML, CSS, JavaScript, Font Awesome, Google Fonts

## Structure
```
quote-generator/
├── app.py              # routes and API calls
├── database.py         # SQLite functions
├── requirements.txt
├── README.md
├── .gitignore
├── templates/index.html
├── static/css/style.css
├── static/js/script.js
└── screenshots/screenshot.png
```

## Installation and running
1. Create a virtual environment: `python -m venv venv`
2. Activate it: `venv\Scripts\activate` (Windows) or `source venv/bin/activate` (macOS/Linux)
3. Install dependencies: `pip install -r requirements.txt`
4. Start the app: `python app.py`
5. Open http://127.0.0.1:5000/

## API
Quotes come from https://dummyjson.com/quotes/random (no key needed). Only Flask calls it, with a 5-second timeout.

## Database
`quotes.db` is created automatically. Table `quotes_history`: `id`, `quote` (unique), `author`, `fetched_at` (UTC). A repeated quote keeps its original time.

## Screenshot
![QuoteVerse](screenshots/screenshot.png)

*Screenshot uses sample quotes.*

## Future improvements
- Search history
- Favourite quotes
- Delete or export history
