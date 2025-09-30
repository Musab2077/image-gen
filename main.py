from openai import OpenAI
from dotenv import load_dotenv
import cv2
import os
import io

load_dotenv()
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")

client = OpenAI(api_key=OPENAI_API_KEY)

def load_image_as_file(path: str):
    img = cv2.imread(path)
    success, buffer = cv2.imencode(".png", img)
    if not success:
        raise ValueError("Could not encode image")
    # Wrap as a file-like object with proper name
    return ("image.png", io.BytesIO(buffer.tobytes()), "image/png")

# prepare image as file
image_file = load_image_as_file("data/test.png")

# call edit
result = client.images.edit(
    model="gpt-image-1",
    image=image_file,  # 👈 tuple (filename, fileobj, mimetype)
    prompt="make the man superman",
    size="1024x1024"   # must be a string, not shape
)

image_url = result.data[0].url
print("✅ Edited image URL:", image_url)

print("✔️ data result", result.data[0])