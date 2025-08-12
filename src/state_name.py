import requests

def get_state_name(input_city):
    """
    Finds the Indian state for a given city or place.

    Args:
        input_city (str): The name of the city or place.
                          e.g., "Howrah", "Connaught Place, Delhi", "Vijayawada".

    Returns:
        str: The state name (e.g., "West Bengal") if found in India.
             Returns "not in india" if the place is not found, is outside India,
             or is an Indian territory without a 'state' designation in the API response.
    """
    url = "https://nominatim.openstreetmap.org/search"
    params = {
        "q": f"{input_city}, India",
        "format": "json",
        "addressdetails": 1,
        "limit": 1
    }
    headers = {
        # Using a descriptive user-agent is required by Nominatim's usage policy.
        # Remember to replace the placeholder email.
        "User-Agent": "state-resolver-script/1.0 (contact: youremail@example.com)"
    }

    try:
        r = requests.get(url, params=params, headers=headers, timeout=15)
        r.raise_for_status()  # Raise an HTTPError for bad responses (4xx or 5xx)
        results = r.json()

        # 1. Check if the API returned any results for the query.
        if not results:
            return "not in india"

        address = results[0].get("address", {})

        # 2. Check if the result is in India and has a 'state' key.
        if address.get("country_code") == "in" and address.get("state"):
            return address["state"]
        else:
            # Return if country_code is not 'in' or the 'state' key is missing.
            return "not in india"

    except requests.exceptions.RequestException:
        # 3. Handle network errors (e.g., timeout, no connection).
        # We can treat this as "not found" for the purpose of this function.
        return "not in india"