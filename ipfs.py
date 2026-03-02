import requests
import json

PINATA_JWT = "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJ1c2VySW5mb3JtYXRpb24iOnsiaWQiOiI5ZWE4OTFlMS0zNWZiLTQ3MGQtOTQ2My00MzI5MjYzMWQ4YmIiLCJlbWFpbCI6InNoZWlsYXdtQHNlYXMudXBlbm4uZWR1IiwiZW1haWxfdmVyaWZpZWQiOnRydWUsInBpbl9wb2xpY3kiOnsicmVnaW9ucyI6W3siZGVzaXJlZFJlcGxpY2F0aW9uQ291bnQiOjEsImlkIjoiRlJBMSJ9LHsiZGVzaXJlZFJlcGxpY2F0aW9uQ291bnQiOjEsImlkIjoiTllDMSJ9XSwidmVyc2lvbiI6MX0sIm1mYV9lbmFibGVkIjpmYWxzZSwic3RhdHVzIjoiQUNUSVZFIn0sImF1dGhlbnRpY2F0aW9uVHlwZSI6InNjb3BlZEtleSIsInNjb3BlZEtleUtleSI6IjYzNTU4MTE3NjBhNzM5NmRmYjk0Iiwic2NvcGVkS2V5U2VjcmV0IjoiMTAyZTk2Njg0MTljYzM3NWRjMzFmOGJmYmI2Njc1ZWFkODVkMTU1ZWQ2ZjdhZmIyOGQ1YTlkYTQ2OWIyZTJmMiIsImV4cCI6MTgwNDAwMDIyM30.tJaSs9kpZCpZG41QszwBDsDU2_sgEl1Y1rRFFwXnLSQ"

def pin_to_ipfs(data):
    assert isinstance(data, dict), f"Error pin_to_ipfs expects a dictionary"

    url = "https://api.pinata.cloud/pinning/pinJSONToIPFS"
    headers = {
        "Authorization": f"Bearer {PINATA_JWT}",
        "Content-Type": "application/json"
    }
    payload = {"pinataContent": data}

    response = requests.post(url, headers=headers, json=payload)
    assert response.status_code == 200, f"Failed to pin: {response.text}"

    cid = response.json()["IpfsHash"]
    return cid

def get_from_ipfs(cid, content_type="json"):
    assert isinstance(cid, str), f"get_from_ipfs accepts a cid in the form of a string"

    url = f"https://gateway.pinata.cloud/ipfs/{cid}"
    response = requests.get(url)
    assert response.status_code == 200, f"Failed to fetch: {response.text}"

    data = response.json()

    assert isinstance(data, dict), f"get_from_ipfs should return a dict"
    return data
