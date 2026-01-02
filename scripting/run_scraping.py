from scraping.image_scrapper import (
    setup_driver,
    accept_cookies,
    search_images,
    download_images
)

CLASSES = [
    "Stop Sign",
    "No Entry Sign",
    "Speed Limit Sign"
]

NUM_IMAGES = 10
CHROMEDRIVER_PATH = r"C:\Users\LTP-7\Downloads\chromedriver-win64\chromedriver-win64\chromedriver.exe"
BASE_URL = "https://www.gettyimages.in/"

if __name__ == "__main__":
    driver = setup_driver(CHROMEDRIVER_PATH)
    driver.get(BASE_URL)
    accept_cookies(driver)

    for cls in CLASSES:
        print(f"\n🔍 Downloading images for class: {cls}")
        search_images(driver, cls)
        download_images(
            driver,
            output_dir=f"data/raw/images/{cls.replace(' ', '_')}",
            num_images=NUM_IMAGES
        )

    driver.quit()
