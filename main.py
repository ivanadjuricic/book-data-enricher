import requests
import pandas as pd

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
        
        # PARSIRANJE JSON ODGOVORA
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

# Test
if __name__ == "__main__":
    result = get_missing_data("1984", "George Orwell")
    if result:
        print("Success!")

