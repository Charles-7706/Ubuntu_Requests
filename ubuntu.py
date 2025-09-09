

import requests
import os
import hashlib
from urllib.parse import urlparse

def get_file_hash(content):
    """Generate SHA256 hash of file content."""
    return hashlib.sha256(content).hexdigest()

def main():
    print("Welcome to the Ubuntu Image Fetcher")
    print("A tool for mindfully collecting images from the web\n")
    
    # Get multiple URLs from user
    urls = input("Please enter image URLs (separate with spaces): ").split()
    
    # Create directory if it doesn't exist
    os.makedirs("Fetched_Images", exist_ok=True)
    
    downloaded_hashes = set()
    
    for url in urls:
        try:
            response = requests.get(url, timeout=10, stream=True)
            response.raise_for_status()
            
            # Check Content-Type
            content_type = response.headers.get("Content-Type", "")
            if not content_type.startswith("image/"):
                print(f"✗ Skipping {url} (Not an image, Content-Type={content_type})")
                continue
            
            # Check Content-Length
            content_length = response.headers.get("Content-Length")
            if content_length and int(content_length) > 10 * 1024 * 1024:  # >10MB
                print(f"✗ Skipping {url} (File too large: {content_length} bytes)")
                continue
            
            # Get content
            content = response.content
            file_hash = get_file_hash(content)
            
            if file_hash in downloaded_hashes:
                print(f"✗ Duplicate image skipped: {url}")
                continue
            
            downloaded_hashes.add(file_hash)
            
            # Extract filename from URL or generate one
            parsed_url = urlparse(url)
            filename = os.path.basename(parsed_url.path)
            if not filename:
                filename = f"image_{len(downloaded_hashes)}.jpg"
            
            filepath = os.path.join("Fetched_Images", filename)
            
            with open(filepath, 'wb') as f:
                f.write(content)
            
            print(f"✓ Successfully fetched: {filename}")
            print(f"✓ Image saved to {filepath}")
        
        except requests.exceptions.RequestException as e:
            print(f"✗ Connection error for {url}: {e}")
        except Exception as e:
            print(f"✗ An error occurred for {url}: {e}")
    
    print("\nAll downloads complete. Connection strengthened. Community enriched.")

if __name__ == "__main__":
    main()

