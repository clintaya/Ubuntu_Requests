# Ubuntu-Inspired Image Fetcher

import os
import requests
from urllib.parse import urlparse

def fetch_image():
    print("Ubuntu-Inspired Image Fetcher")
    print("The Wisdom of Ubuntu: 'I am because we are'\n")

# Prompt for image URL
url = input(" https://res.cloudinary.com/canonical/image/fetch/f_auto,q_auto,fl_sanitize,c_fill,w_1036/https%3A%2F%2Fubuntu.com%2Fwp-content%2Fuploads%2F2d48%2Freflection.jpeg: ").strip()

# Create directory if not exists
folder = "Fetched_image"
os.makedirs(folder, exist_ok=True)

try:
    # Fetch image
    r = requests.get(url, timeout=10)
    r.raise_for_status()

    # Extract or assign filename
    name = os.path.basename(urlparse(url).path) or "Fetched_image.png"
    path = os.path.join(folder, name)

    # Save image
    with open(path, "wb") as f:
        f.write(r.content)

    print(f"Image saved successfully as '{path}'")

except requests.exceptions.RequestException as e:
    print(f"Unable to fetch image: {e}")

print("Ubuntu Spirit: I am because we are.")
