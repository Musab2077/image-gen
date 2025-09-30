import requests
import uuid
from dotenv import load_dotenv
import os

RUNWARE_API_KEY=os.getenv("RUNWARE_API_KEY")

BASE_URL = "https://api.runware.ai/v1/tasks"   # check docs for latest endpoint

# Unique task id
task_id = str(uuid.uuid4())

# Prepare payload for image → image
payload = {
    "taskType": "imageInference",
    "taskUUID": task_id,
    "positivePrompt": "make the man superman",
    "seedImage": "https://images.pexels.com/photos/2379004/pexels-photo-2379004.jpeg?auto=compress&cs=tinysrgb&w=1260&h=750&dpr=1", 
    "model": "runware:101@1",  # Example: Stable Diffusion model, replace with desired model id
    "width": 1024,
    "height": 1024,
    "strength": 0.7,           # how much to follow seed image
    "numberResults": 1,
    "outputType": "URL",
    "outputFormat": "png"
}

headers = {
    "Authorization": f"Bearer 7xnSMKZkBf37hdhRD8sw6wlNfiMoP4IS",
    "Content-Type": "application/json"
}

# Send request
response = requests.post(BASE_URL, json=[payload], headers=headers)

if response.status_code == 200:
    data = response.json()
    print("✅ Success!")
    print(data)
    # Typically you'll find image URLs in data['results'][0]['imageURL'] or similar
else:
    print("❌ Error:", response.status_code, response.text)
