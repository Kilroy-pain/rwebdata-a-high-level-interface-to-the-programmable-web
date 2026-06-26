import json
import numpy as np
import pandas as pd
import requests
from typing import Any, Dict, List, Union

def flatten_json(nested_json: Union[Dict, List], parent_key: str = '', sep: str = '_') -> Dict:
    """
    Flattens a nested JSON object into a flat dictionary.

    Args:
        nested_json (Union[Dict, List]): The JSON object to flatten.
        parent_key (str): The base key string for recursion.
        sep (str): Separator for nested keys.

    Returns:
        Dict: A flattened dictionary.
    """
    items = []
    if isinstance(nested_json, dict):
        for k, v in nested_json.items():
            new_key = f"{parent_key}{sep}{k}" if parent_key else k
            if isinstance(v, (dict, list)):
                items.extend(flatten_json(v, new_key, sep=sep).items())
            else:
                items.append((new_key, v))
    elif isinstance(nested_json, list):
        for i, v in enumerate(nested_json):
            new_key = f"{parent_key}{sep}{i}" if parent_key else str(i)
            if isinstance(v, (dict, list)):
                items.extend(flatten_json(v, new_key, sep=sep).items())
            else:
                items.append((new_key, v))
    return dict(items)

def json_to_dataframe(json_data: Union[Dict, List]) -> pd.DataFrame:
    """
    Converts a JSON object into a Pandas DataFrame.

    Args:
        json_data (Union[Dict, List]): The JSON object to convert.

    Returns:
        pd.DataFrame: A DataFrame representation of the JSON data.
    """
    if isinstance(json_data, list):
        flat_data = [flatten_json(item) for item in json_data]
    else:
        flat_data = [flatten_json(json_data)]
    return pd.DataFrame(flat_data)

def fetch_and_process_data(url: str) -> pd.DataFrame:
    """
    Fetches JSON data from a URL and converts it into a Pandas DataFrame.

    Args:
        url (str): The URL to fetch the JSON data from.

    Returns:
        pd.DataFrame: A DataFrame representation of the fetched JSON data.
    """
    response = requests.get(url)
    response.raise_for_status()  # Raise an error for bad HTTP responses
    json_data = response.json()
    return json_to_dataframe(json_data)

if __name__ == '__main__':
    # Dummy JSON data for testing
    dummy_json = {
        "user": {
            "id": 1,
            "name": "John Doe",
            "address": {
                "city": "New York",
                "zipcode": "10001"
            },
            "posts": [
                {"id": 101, "title": "Post 1", "content": "Content 1"},
                {"id": 102, "title": "Post 2", "content": "Content 2"}
            ]
        }
    }

    # Test flatten_json function
    flat_json = flatten_json(dummy_json)
    print("Flattened JSON:")
    print(flat_json)

    # Test json_to_dataframe function
    df = json_to_dataframe(dummy_json)
    print("\nDataFrame from JSON:")
    print(df)

    # Test fetch_and_process_data function with a public API
    # Replace with a valid API endpoint for real testing
    # Example: url = "https://jsonplaceholder.typicode.com/users"
    url = "https://jsonplaceholder.typicode.com/posts"
    try:
        fetched_df = fetch_and_process_data(url)
        print("\nFetched DataFrame from URL:")
        print(fetched_df.head())
    except Exception as e:
        print(f"Error fetching data: {e}")