import requests
import base64
import os
from dotenv import load_dotenv
import json
load_dotenv()

XERO_CLIENT_ID = os.getenv("XERO_CLIENT_ID")
XERO_CLIENT_SECRET = os.getenv("XERO_CLIENT_SECRET")

def get_basic_auth_header(client_key, client_secret):
    credentials = f"{client_key}:{client_secret}"
    encoded_credentials = base64.b64encode(credentials.encode("utf-8")).decode("utf-8")
    return {"Authorization": f"Basic {encoded_credentials}"}

def post_to_endpoint(url, data, client_key=None, client_secret=None, headers=None):
    if client_key and client_secret:
        auth_header = get_basic_auth_header(client_key, client_secret)
        if headers:
            headers.update(auth_header)
        else:
            headers = auth_header
    response = requests.post(url, data=data, headers=headers)
    response.raise_for_status()
    return response.json()

def get_invoices(access_token):
    url = "https://api.xero.com/api.xro/2.0/Invoices"
    headers = {
        "Authorization": f"Bearer {access_token}",
        "Accept": "application/json"
    }
    response = requests.get(url, headers=headers)
    response.raise_for_status()
    return response.json()


# Example usage:
if __name__ == "__main__":
    endpoint_url = "https://identity.xero.com/connect/token"
    payload = {
        "grant_type": "client_credentials",
        "scope": "accounting.transactions accounting.transactions"
    }

    result = post_to_endpoint(url=endpoint_url, data=payload, client_key=XERO_CLIENT_ID, client_secret=XERO_CLIENT_SECRET, headers={"Content-Type": "application/x-www-form-urlencoded"})
    get_invoices = get_invoices(access_token=result.get("access_token"))
    
    # For Limiting the output to first 5 invoices
    invoices_list = get_invoices.get("Invoices")
    limited_invoices = invoices_list[:5]
    print(json.dumps(limited_invoices, indent=4))
    
    # To get all invoices, uncomment the line below
    # print(json.dumps(get_invoices, indent=4))