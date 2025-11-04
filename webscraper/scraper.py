from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from webdriver_manager.chrome import ChromeDriverManager
import time
import os
import requests

# Initialize Chrome
driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
driver.get("https://unsplash.com/s/photos/dog")
time.sleep(3)  # Allow dynamic content to load

# Create folder for images
os.makedirs("images", exist_ok=True)

# ------------------------------
# 1️⃣  SCRAPE TEXT CONTENT
# ------------------------------
# Collect all visible text (e.g., titles or descriptions)
text_elements = driver.find_elements(By.TAG_NAME, "p")
print("\n📝 TEXT FOUND ON PAGE:")
for elem in text_elements[:10]:
    text = elem.text.strip()
    if text:
        print("-", text)

# ------------------------------
# 2️⃣  SCRAPE IMAGES (alternate ones)
# ------------------------------
images = driver.find_elements(By.TAG_NAME, "img")

print("\n📸 DOWNLOADING IMAGES...")
img_counter = 1  # To keep numbering normal (1, 2, 3...)
for i, img in enumerate(images):
    #if i % 2 == 0:  # pick alternate images only (even-indexed)
    src = img.get_attribute("src")
    if src and src.startswith("http"):
        try:
            response = requests.get(src, timeout=10)
            with open(f"images/image_{img_counter}.jpg", "wb") as f:
                f.write(response.content)
            print(f"✅ Saved image_{img_counter}.jpg")
            img_counter += 1
        except Exception as e:
            print(f"⚠️ Failed to download image {i+1}: {e}")

print("\n🎯 Done!")
print("Page title:", driver.title)

driver.quit()
