# 📚 Book Data Enricher

A Python script that enriches a CSV file containing basic book information with additional metadata from the [Open Library API](https://openlibrary.org/developers/api).

## Features

- Fetches additional book metadata (first sentence, subjects, places, time periods)
- Handles API errors gracefully
- Rate limiting to respect API limits
- Exports enriched data to XML format

## Requirements

- Python 3.7+
- Libraries listed in `requirements.txt`

## Installation

1. Clone the repository:
```bash
git clone https://github.com/ivanadjuricic/book-data-enricher.git
cd book-data-enricher
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

## Usage

1. Prepare your `books.csv` file with at least these columns:
   - `title` - Book title
   - `author` - Book author
   - `id` - Unique identifier (optional)
   - `published` - Publication year (optional)
   - `genre` - Book genre (optional)

Example `books.csv`:
```csv
id,title,author,published,genre
1,1984,George Orwell,1949,Dystopian
2,To Kill a Mockingbird,Harper Lee,1960,Fiction
3,The Great Gatsby,F. Scott Fitzgerald,1925,Classic
```

2. Run the script:
```bash
python main.py
```

3. Find the enriched data in `books.xml`

## Output Example
```xml
<library>
  <book id="1">
    <title>1984</title>
    <author>George Orwell</author>
    <published>1949</published>
    <genre>Dystopian</genre>
    <first_sentence>It was a bright cold day in April...</first_sentence>
    <subject>Fiction, Totalitarianism, Surveillance</subject>
    <place>London, Oceania</place>
    <time_period>1984</time_period>
  </book>
</library>
```

## Project Structure
```
book-data-enricher/
├── main.py              # Main script
├── requirements.txt     # Python dependencies
├── books.csv           # Input file (sample included)
├── books.xml           # Output file (generated)
├── README.md           # This file
└── .gitignore          # Git ignore file
```

## API Rate Limits

The script respects Open Library's rate limit of 100 requests per 5 minutes by adding a 1-second delay between requests.

## Error Handling

The script handles:
- Connection errors (no internet)
- Timeouts
- Books not found in the database
- Missing data fields

## Future Improvements

- [ ] Add progress bar
- [ ] Support multiple output formats (JSON, CSV)
- [ ] Parallel API requests with proper rate limiting
- [ ] Retry logic for failed requests

## License

MIT License - feel free to use this project for learning!

## Author

Ivana Đuričić - [GitHub](https://github.com/ivanadjuricic)
```

---

# requirements.txt
```
requests==2.31.0
pandas==2.2.0
lxml==5.1.0
```

---

# .gitignore
```
# Python
__pycache__/
*.py[cod]
*$py.class
*.so
.Python
env/
venv/
ENV/

# Output files
books.xml

# IDE
.vscode/
.idea/
*.swp
*.swo

# OS
.DS_Store
Thumbs.db