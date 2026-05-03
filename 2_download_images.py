# 2_download_images.py (Final Fixed Version)
import pandas as pd
import requests
import os
from tqdm import tqdm
from urllib.parse import urlparse

# --- Configuration ---
subset_filename = 'fakeddit_subset_50k.tsv'
image_directory = 'subset_images'

# --- Script ---
os.makedirs(image_directory, exist_ok=True)

try:
    df_subset = pd.read_csv(subset_filename, sep='\t')
except FileNotFoundError:
    print(f"Error: Run '1_create_subset.py' first to create the subset file.")
    exit()

print(f"Starting download of {len(df_subset)} images to the '{image_directory}' folder...")

def download_image(url, filepath):
    try:
        response = requests.get(url, stream=True, timeout=15)
        if response.status_code == 200:
            with open(filepath, 'wb') as f:
                for chunk in response.iter_content(1024):
                    f.write(chunk)
            return True
    except requests.exceptions.RequestException:
        return False
    return False

# --- Download Loop with Correct tqdm Usage ---
for _, row in tqdm(df_subset.iterrows(), total=df_subset.shape[0]):
    image_url = row['image_url']
    post_id = row['id']
    
    # Parse the URL to cleanly get the extension
    try:
        path = urlparse(image_url).path
        ext = os.path.splitext(path)[1]
        if not ext or ext.lower() not in ['.jpg', '.jpeg', '.png', '.gif']:
            ext = '.jpg'
    except Exception:
        ext = '.jpg'
    
    # Filepath for saving
    filepath = os.path.join(image_directory, f"{post_id}{ext}")
    
    # Download only if not already present
    if not os.path.exists(filepath):
        download_image(image_url, filepath)

print("\n✅ Image download complete!")
