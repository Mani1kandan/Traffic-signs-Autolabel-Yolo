import os
import time
import requests
from io import BytesIO
from PIL import Image

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException
def setup_driver(chromedriver_path: str) -> webdriver.Chrome:
    chrome_options = Options()
    chrome_options.add_argument("--start-maximized")
    service = Service(chromedriver_path)
    return webdriver.Chrome(service=service, options=chrome_options)
def accept_cookies(driver):
    try:
        WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable((By.CLASS_NAME, "yPlZ5MonAJfLDFfKYGig"))
        ).click()
        time.sleep(1)

        WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable((By.CLASS_NAME, "lHee99IZSSnoL2pZ2zi4"))
        ).click()
        time.sleep(1)
    except Exception:
        pass
def search_images(driver, query: str):
    search_box = WebDriverWait(driver, 15).until(
        EC.presence_of_element_located((By.NAME, "phrase"))
    )
    search_box.clear()
    search_box.send_keys(query)
    search_box.submit()
    time.sleep(5)
def scroll_page(driver, scrolls=3):
    for _ in range(scrolls):
        driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
        time.sleep(2)
def go_to_next_page(driver) -> bool:
    try:
        next_btn = WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable((By.XPATH, "//span[normalize-space()='NEXT']"))
        )
        next_btn.click()
        time.sleep(4)
        return True
    except TimeoutException:
        return False
def download_images(driver, output_dir, num_images):
    os.makedirs(output_dir, exist_ok=True)
    downloaded = 0
    seen_urls = set()

    while downloaded < num_images:
        scroll_page(driver)

        images = driver.find_elements(By.TAG_NAME, "img")
        print(f"Found {len(images)} images on page")

        for img in images:
            if downloaded >= num_images:
                break

            src = img.get_attribute("src")
            if not src or "media.gettyimages.com" not in src:
                continue
            if src in seen_urls:
                continue

            try:
                resp = requests.get(src, timeout=10)
                if resp.status_code != 200:
                    continue
                if "image" not in resp.headers.get("Content-Type", ""):
                    continue

                image = Image.open(BytesIO(resp.content)).convert("RGB")
                image.save(os.path.join(output_dir, f"image_{downloaded+1}.jpg"))

                seen_urls.add(src)
                downloaded += 1
                print(f"Downloaded {downloaded}/{num_images}")

            except Exception:
                continue

        if downloaded < num_images:
            if not go_to_next_page(driver):
                print("❌ No more pages available")
                break

    print(f"✅ Finished downloading {downloaded} images")
