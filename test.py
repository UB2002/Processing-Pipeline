import requests
import json
import os
 
# Configuration
URL = "http://127.0.0.1:8000/api/process"
FILE_PATH = "final_image_protected.pdf"
OUTPUT_FILE = "response.json"
CLAIM_ID = "CLAIM_123456"

def test_backend():
    if not os.path.exists(FILE_PATH):
        print(f"Error: {FILE_PATH} not found.")
        return

    print(f"Sending {FILE_PATH} to {URL}...")

    # Prepare the file and data
    with open(FILE_PATH, "rb") as f:
        files = {"file": (os.path.basename(FILE_PATH), f, "application/pdf")}
        data = {"claim_id": CLAIM_ID}

        try:
            # Send the request
            response = requests.post(URL, data=data, files=files)
            
            # Check for success
            if response.status_code == 200:
                result = response.json()
                print("Success! Writing response to", OUTPUT_FILE)
                
                with open(OUTPUT_FILE, "w") as out:
                    json.dump(result, out, indent=2)
            else:
                print(f"Failed with status code: {response.status_code}")
                print("Response:", response.text)

        except Exception as e:
            print(f"An error occurred: {str(e)}")

if __name__ == "__main__":
    test_backend()
