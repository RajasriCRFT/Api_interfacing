
import requests

# 1. Define API URLs
API_URL = "https://jsonplaceholder.typicode.com/posts"

INVALID_URL = "https://jsonplaceholder.typicode.com/invalid-route"


# 2. Define custom exceptions
class ClientError(Exception):
    pass


class ServerError(Exception):
    pass


# 3. Handle HTTP status codes
def handle_status_code(status_code):

    if 200 <= status_code < 300:
        print(f"Successful API response: {status_code} - Success")

    elif 400 <= status_code < 500:
        print(f"HTTP Status: {status_code} - Client Error")
        raise ClientError("Client error received")

    elif 500 <= status_code < 600:
        print(f"HTTP Status: {status_code} - Server Error")
        raise ServerError("Server error received")

    else:
        raise ValueError(f"Unexpected status: {status_code}")


# 4. Connect to API and safely parse data
def fetch_api_data(url):

    try:
        response = requests.get(url, timeout=10)

        # Capture HTTP status code
        status_code = response.status_code

        handle_status_code(status_code)

        # Convert JSON response into Python data
        payload = response.json()

        # Handle list response
        if isinstance(payload, list):

            if not payload:
                print("No records found.")
                return

            record = next(iter(payload), {})

        else:
            record = payload

        # Validate dictionary format
        if not isinstance(record, dict):
            print("Invalid data format.")
            return

        # Safely extract values using get()
        post_id = record.get("id", "Unknown")
        user_id = record.get("userId", "Unknown")

        title = str(
            record.get("title") or "Default Token"
        ).strip()

        body = str(
            record.get("body") or "Default Body"
        ).strip()

        # Display extracted data
        print("Title extracted successfully.")
        print(f"Post ID: {post_id}")
        print(f"User ID: {user_id}")
        print(f"Title: {title}")
        print(f"Extracted title length: {len(title)}")
        print(f"Extracted body length: {len(body)}")

    except requests.exceptions.Timeout:
        print("Network Error: Request timed out.")

    except requests.exceptions.ConnectionError:
        print("Network Error: Unable to connect to API.")

    except requests.exceptions.RequestException as error:
        print(f"Request Error: {error}")

    except (ClientError, ServerError, ValueError) as error:
        print(f"Exception output: {error}")


# 5. Test simulated server errors
def test_server_error():

    try:
        handle_status_code(500)

    except ServerError as error:
        print(f"Exception output: {error}")


# 6. Main execution
if __name__ == "__main__":

    print("DAY 1 - PYTHON API INTERFACING")
    print("-" * 50)

    print("\nTEST 1: Valid API Request")
    fetch_api_data(API_URL)

    print("\nTEST 2: Invalid API Request")
    fetch_api_data(INVALID_URL)

    print("\nTEST 3: Simulated Server Error")
    test_server_error()

    print("\nExecution completed safely.")
