# Movie Project

A Python command-line application to manage a personal movie collection. Movies are
stored in a SQLite database, fetched from the OMDb API, and can be displayed on a
generated static website.

## Features

- Add, update, delete, and list movies stored in a SQLite database
- Fetch movie information (year, rating, poster) from the OMDb API by title
- Show statistics: average rating, median, best/worst movie, random pick
- Filter and sort movies by rating or year
- Generate a static HTML website showing the movie collection

## Project Structure

```
Movie_Project/
├── main.py                  # Entry point (CLI menu)
├── movie_fetcher.py         # OMDb API client
├── website_generator.py     # Generates index.html from template
├── requirements.txt
├── .gitignore
├── README.md
├── data/
│   └── movies.db            # SQLite database
├── static/
│   └── style.css
├── templates/
│   ├── index_template.html  # Template with placeholders
│   └── index.html           # Generated output
└── storage/
    ├── __init__.py
    └── movie_storage_sql.py # DB access layer
```

## Setup

1. Clone the repository and enter the project folder:
   ```bash
   git clone <repo-url>
   cd Movie_Project
   ```

2. Create and activate a virtual environment:
   ```bash
   python -m venv .venv
   source .venv/bin/activate    # macOS/Linux
   ```

3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

4. Create a `.env` file in the project root with your OMDb API key:
   ```
   API_KEY=your_omdb_api_key_here
   ```

## Usage

Run the application from the project root:

```bash
python main.py
```

You'll see a menu with options to list, add, delete, update movies, view statistics,
and generate the website. The generated site will be at `templates/index.html`.

## Requirements

See `requirements.txt` for the full list. Main dependencies:

- `sqlalchemy` — database access
- `requests` — OMDb API calls
- `python-dotenv` — load API key from `.env`
- `matplotlib` — rating histogram
