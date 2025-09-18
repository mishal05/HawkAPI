# client/hawk_client.py
import json
import requests
from mohawk import Sender

BASE = "http://127.0.0.1:8000"

CREDENTIALS = {
    "id": "user123",
    "key": "supersecretkey123",
    "algorithm": "sha256"
}

def get_menu():
    r = requests.get(f"{BASE}/menu")
    print("GET /menu ->", r.status_code, r.json())

def place_order(item="Pizza", quantity=1):
    url = f"{BASE}/order"
    payload = {"item": item, "quantity": quantity}
    content = json.dumps(payload)
    # Create Hawk header for this request
    sender = Sender(CREDENTIALS, url, 'POST', content=content, content_type='application/json')
    headers = {'Authorization': sender.request_header, 'Content-Type': 'application/json'}
    r = requests.post(url, headers=headers, data=content)
    print("POST /order ->", r.status_code, r.text)
    return sender.request_header  # return header so you can paste into Swagger Authorize

def delete_order(order_id, auth_header):
    url = f"{BASE}/order/{order_id}"
    # For DELETE we also need a valid Hawk header; we must re-create signature for this URL+method.
    sender = Sender(CREDENTIALS, url, 'DELETE', content='', content_type='')
    headers = {'Authorization': sender.request_header}
    r = requests.delete(url, headers=headers)
    print(f"DELETE /order/{order_id} ->", r.status_code, r.text)

if __name__ == "__main__":
    get_menu()
    hawk_header = place_order("Burger", 2)
    print("\nCopy this Authorization header into Swagger Authorize box:\n")
    print(hawk_header)
    # If you want to test delete programmatically:
    # delete_order("1", hawk_header)
