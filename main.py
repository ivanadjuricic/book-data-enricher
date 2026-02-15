import requests
import pandas as pd
import time as time_module # Renamed to avoid shadowing

def get_missing_data(title, author):
    """
    This function takes a title and author as input and 
    queries the Open Library API to retrieve any missing data.
    It returns the response in JSON format.
    """
    print(f"[INFO] Searching for: {title} by {author}")
    
    # Construct the URL for the API query
    url = "https://openlibrary.org/search.json"
    params = {"title": title, "author": author}
    
    try:
        response = requests.get(url=url, params=params, timeout=10)
        response.raise_for_status()  # Raises error for bad status codes
        data = response.json()
        
        print(f"[DEBUG] API URL: {response.url}")
        
        if "error" in data:
            print(f"[ERROR] API returned error: {data['error']}")
            return None
        
        # PARSING JSON RESPONSE
        if data.get("num_found", 0) > 0:
            first_book = data["docs"][0]
            
            # Extract fields with defaults
            return {
                "first_sentence": first_book.get("first_sentence", []),
                "subject": first_book.get("subject", []),
                "place": first_book.get("place", []),
                "time_period": first_book.get("time", [])
            }
        else:
            print(f"[WARNING] Book not found: {title}")
            return None
    
    except requests.exceptions.ConnectionError:
        print("[ERROR] Cannot connect to server.")
        return None
    except requests.exceptions.Timeout:
        print("[ERROR] Request timed out.")
        return None
    except requests.exceptions.RequestException as e:
        print(f"[ERROR] Request failed: {e}")
        return None
    except Exception as e:
        print(f"[ERROR] Unexpected error: {e}")
        return None

# Test error handling
"""if __name__ == "__main__":
    result = get_missing_data("1984", "George Orwell")
    if result:
        print("Success!")"""
        
 # CSV AND XML LOGIC
def enrich_books_data(input_csv='books.csv', output_xml='books.xml'):
    """Read CSV, enrich data, save to XML."""
    print(f"[INFO] Reading {input_csv}...")
    df = pd.read_csv(input_csv)
    
    # Add new columns
    df["first_sentence"] = ''
    df["subject"] = ''
    df["place"] = ''
    df["time_period"] = ''
    
    total_books = len(df)
    print(f"[INFO] Found {total_books} books to process\n")
    
    # Process each book
    for index, row in df.iterrows():
        print(f"{'='*60}")  # Separator
        print(f"\n[INFO] Processing book {index + 1}/{total_books}")
        
        missing_data = get_missing_data(row["title"], row["author"])
        
        if missing_data:
            # Join lists into comma-separated strings
            if missing_data["first_sentence"]:
                df.at[index, 'first_sentence'] = ', '.join(missing_data["first_sentence"])
            
            if missing_data["subject"]:
                df.at[index, 'subject'] = ', '.join(missing_data["subject"][:5])
            
            if missing_data["place"]:
                df.at[index, 'place'] = ', '.join(missing_data["place"][:3])
            
            if missing_data["time_period"]:
                df.at[index, 'time_period'] = ', '.join(missing_data["time_period"][:3])
            
            print(f"[SUCCESS] Data enriched for: {row['title']}")
            
        else:
            print(f"[SKIP] No additional data found")
        
        # Rate limiting
        if index < total_books - 1:
            time_module.sleep(1)
        
        print()
    
    # Save to XML
    print(f"{'='*60}")
    print(f"\n[INFO] Saving results to {output_xml}...")
    
    df.to_xml(
        output_xml,
        parser="etree", # XML parser (standard)
        root_name='library', # <library> - maintag
        row_name='book', # <book> - tag for every row
        index=False, # without pandas index
        attr_cols=['id'], #  attributes
        elem_cols=['title', 'author', 'published', 'genre', # these columns are going to be the ELEMENTS in <book>
                   'first_sentence', 'subject', 'place', 'time_period']
    )
    
    print(f"[SUCCESS] Done! Results saved to {output_xml}")
    print(f"[INFO] Processed {total_books} books")


if __name__ == "__main__":
    enrich_books_data()
