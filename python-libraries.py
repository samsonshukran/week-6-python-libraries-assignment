import requests
import os
from urllib.parse import urlparse

def get_filename_from_url(url):
    """Extract filename from URL or generate one."""
    parsed_url = urlparse(url)
    filename = os.path.basename(parsed_url.path)
    if not filename:
        filename = "downloaded_image.jpg"
    return filename

def fetch_image(url):
    """Fetch and save a single image."""
    try:
        os.makedirs("Fetched_Images", exist_ok=True)

        headers = {"User-Agent": "UbuntuFetcher/1.0 (+Ubuntu Philosophy)"}
        response = requests.get(url, headers=headers, timeout=10)
        response.raise_for_status()

        # Check Content-Type more flexibly
        content_type = response.headers.get("Content-Type", "").lower()
        print("DEBUG Content-Type:", content_type)  # optional for troubleshooting

        if "image" not in content_type:
            print(f"✗ Skipping {url} (Not an image, got {content_type})")
            return

        filename = get_filename_from_url(url)
        filepath = os.path.join("Fetched_Images", filename)

        with open(filepath, "wb") as f:
            f.write(response.content)

        print(f"✓ Successfully fetched: {filename}")
        print(f"✓ Image saved to {filepath}")

    except requests.exceptions.RequestException as e:
        print(f"✗ Connection error while fetching {url}: {e}")
    except Exception as e:
        print(f"✗ An error occurred for {url}: {e}")

def main():
    print("Welcome to the Ubuntu Image Fetcher")
    print("A tool for mindfully collecting images from the web\n")

    urls = input("Please enter image URLs (separate multiple with commas): ")
    url_list = [u.strip() for u in urls.split(",") if u.strip()]

    for url in url_list:
        fetch_image(url)

    print("\nConnection strengthened. Community enriched.")

if __name__ == "__main__":
    main()
