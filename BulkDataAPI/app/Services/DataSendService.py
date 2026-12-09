import requests

async def send_data_to_api(data: list[dict], api_url: str):
    """
    Sends a list of dictionaries to the specified API endpoint.

    Args:
        data (list[dict]): The data to send.
        api_url (str): The API endpoint URL.

    Returns:
        dict: The response from the API.
    """
    try:
        response = requests.post(api_url, json=data)
        response.raise_for_status()  # Raise an error for bad responses
        return response.json()
    except requests.exceptions.RequestException as e:
        return {"error": str(e)}