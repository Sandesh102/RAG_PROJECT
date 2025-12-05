from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.chrome.service import Service
from bs4 import BeautifulSoup
import time
import json
import logging

# Setup logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

def setup_driver():
    options = webdriver.ChromeOptions()
    options.add_argument('--headless')
    options.add_argument('--no-sandbox')
    options.add_argument('--disable-dev-shm-usage')
    options.add_argument('--window-size=1920,1080')
    
    service = Service(ChromeDriverManager().install())
    return webdriver.Chrome(service=service, options=options)

def scrape_url(driver, url):
    try:
        logging.info(f"Scraping: {url}")
        driver.get(url)
        
        # Wait for body to be present
        WebDriverWait(driver, 10).until(
            EC.presence_of_element_located((By.TAG_NAME, "body"))
        )
        
        # Additional wait for dynamic content
        time.sleep(3)
        
        # Get page source
        page_source = driver.page_source
        
        # Extract text
        soup = BeautifulSoup(page_source, 'html.parser')
        
        # Remove unwanted elements
        for element in soup(["script", "style", "nav", "footer", "header", "iframe", "noscript"]):
            element.decompose()
        
        # Get text with separator
        text = soup.get_text(separator=' ')
        
        # Clean text
        lines = (line.strip() for line in text.splitlines())
        chunks = (phrase.strip() for line in lines for phrase in line.split("  "))
        text = ' '.join(chunk for chunk in chunks if chunk)
        
        return {
            "url": url,
            "title": driver.title,
            "content": text
        }
        
    except Exception as e:
        logging.error(f"Error scraping {url}: {e}")
        return None

def main():
    urls = [
        "https://yhhits.com/",
        "https://yhhits.com/our-story/",
        "https://yhhits.com/built-by-us/",
        "https://yhhits.com/careers/",
        "https://yhhits.com/insights/",
        "https://yhhits.com/get-in-touch",
    ]
    
    driver = None
    all_data = []
    
    try:
        driver = setup_driver()
        
        for url in urls:
            data = scrape_url(driver, url)
            if data:
                all_data.append(data)
            time.sleep(1)
            
    except Exception as e:
        logging.error(f"Global error: {e}")
    finally:
        if driver:
            driver.quit()
            
    # Save
    with open('scraped_data_full.json', 'w', encoding='utf-8') as f:
        json.dump(all_data, f, indent=2, ensure_ascii=False)
    
    logging.info(f"✅ Saved {len(all_data)} pages with full content")

if __name__ == "__main__":
    main()