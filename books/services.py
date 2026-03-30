import requests

# # Function to consume the external API
# def consuming_external_api(id):
#     # Defining the external URL
#     external_api_url = 'http://localhost:8089/api/v1/spatial-data/insert-into-quad-tree'
#     # Using try-except block to handle any exceptions that my occur
#     try:
#         # Create the header if needed for like security key or any other things.
#         headers = {
#             "Request-Key": "1wU2IR_N0HkdYMsXDc_55a98Zp2xivc"
#         }
#
#         # The query parameters for the request
#         params = {'id': id}
#         # Sending the request with headers and query params
#         # and storing the response in a variable
#         response = requests.get(external_api_url, headers=headers, params=params)
#         # On successful response, we'll get a status code of 200, so comparing
#         # if the request was successful.
#         if response.status_code == 200:
#             print("Request was Successful")
#         else:
#             print("Request was not Successful")
#     # Handling any exceptions that may occur
#     except requests.exceptions.RequestException as e:
#         print(f"Error: {e}")
#         print("Request was not Successful")

def retrieve_external_api(id) :
    try :
        external_api_url = f'https://openlibrary.org/books/{id}.json'
        x = requests.get(external_api_url)
        return x.json()

    except requests.exceptions.RequestException as e:
        print(f"Error: {e}")
        print("Request was not Successful")




