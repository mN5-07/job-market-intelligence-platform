'''
This module contains the Greenhouse ingestion logic. It is responsible for fetching data from the Greenhouse API and transforming it into a format suitable for further processing or storage.

Last Modified: 2024-12-01 | 01:01 PM EST
'''

import httpx

def fetch_greenhouse_data(board_token: str) -> list[dict]:
    """
    Fetches data from the Greenhouse API for a specific job posting.

    Args:
        board_token (str): The API token for accessing the Greenhouse API.

    Returns:
        list[dict]: A list of dictionaries containing the job posting data.


    Checklist:
        [ ] Accept a company board token as an argument.
        [ ] Construct the appropriate API URL.
        [ ] Include full job descriptions in the response.
        [ ] Use HTTPX to issue an HTTP GET request.
        [ ] Set a reasonable request timeout.
        [ ] Handle unsuccessful HTTP status codes.
        [ ] Parse the JSON response.
        [ ] Return the list of raw job dictionaries.
        [ ] Test the function using at least three companies.
    """
    
    # Construct the API URL
    api_url = f"https://boards-api.greenhouse.io/v1/boards/{board_token}/jobs?content=true"

    try:
        # Issue an HTTP GET request with a timeout
        response = httpx.get(api_url, timeout=10.0)

        # Check for unsuccessful status codes
        response.raise_for_status()

        # Parse the JSON response
        job_data = response.json()

        return job_data.get("jobs", [])

    except httpx.HTTPStatusError as e:
        print(f"HTTP error occurred: {e.response.status_code} - {e.response.text}")
        return []
    except httpx.RequestError as e:
        print(f"Request error occurred: {e}")
        return []
    except ValueError as e:
        print(f"JSON parsing error: {e}")
        return []