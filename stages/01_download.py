import os
import requests
import shutil

def download_file(url, target_path):
    print(f"Downloading {url} to {target_path}...")
    with requests.get(url, stream=True) as r:
        r.raise_for_status()
        with open(target_path, 'wb') as f:
            shutil.copyfileobj(r.raw, f)
    print("Download complete.")

def run():
    os.makedirs("download", exist_ok=True)
    
    base_url = "http://tatonettilab-resources.s3-website-us-west-1.amazonaws.com/nsides"
    files = ["OFFSIDES.csv.xz", "TWOSIDES.csv.xz"]
    
    for filename in files:
        url = f"{base_url}/{filename}"
        target_path = os.path.join("download", filename)
        if not os.path.exists(target_path):
            try:
                download_file(url, target_path)
            except Exception as e:
                print(f"Failed to download {url}: {e}")

if __name__ == "__main__":
    run()
