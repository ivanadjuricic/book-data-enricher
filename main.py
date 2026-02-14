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
        
        return data
    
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

