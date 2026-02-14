import requests
import pandas as pd

def get_missing_data(title, author):
    """
    This function takes a title and author as input and 
    queries the Open Library API to retrieve any missing data.
    It returns the response in JSON format.
    """
    # Construct the URL for the API query
    url = "https://openlibrary.org/search.json"
    
    # Define the parameters for the query
    params = {"title": title, "author": author}
    
    # Make the GET request to the API
    response = requests.get(url=url, params=params)
    
    # Parse the response into a JSON object
    data = response.json()
    
    # Return the data
    return data


