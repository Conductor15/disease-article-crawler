from selenium.webdriver.common.by import By
from src.utils.convert_to_datetype import convert_date
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

def crawl_disease_detail(driver, url):

    driver.get(url)
    time.sleep(1)
    data = []
    try:
        container = WebDriverWait(driver,10).until(
            EC.presence_of_element_located(
                (By.XPATH, "//div[@class='box-category-middle timeline_list']")
            )
        )

        posts = container.find_elements(By.XPATH, ".//div[@class='box-category-item']")
    except:
        return []
    
    links = []
    miss = []
    
    for post in posts:
        href = post.find_element(By.XPATH, ".//a[@class='box-category-link-with-avatar img-resize']")
        href = href.get_attribute("href")
        links.append(href)
    
    for i, link in enumerate(links,1):
        driver.get(link)
        time.sleep(1)
        
        print("Current URL:", driver.current_url)
        try:
            title = WebDriverWait(driver,10).until(
                EC.visibility_of_element_located(
                    (By.XPATH, "//h1[@class='detail-title']")
                )
            ).text
            
            date = driver.find_element(By.XPATH, "//span[@class='publish-date']").text
        
            date = convert_date(date).isoformat()
            sapo = driver.find_element(By.XPATH, "//h2[@class='detail-sapo']").text
            
            paragraphs = driver.find_elements(
                By.XPATH,
                "//div[@class='detail-content afcbc-body']/p"
            )
        except:
            miss.append(link)
            continue
        
        content = []
        
        for p in paragraphs:

            text = p.text.strip()

            if not text:
                continue

            if "Xem thêm" in text:
                continue

            content.append(text)

        content = "\n".join(content)
        
        record = {
            "title": title,
            "published": date,
            "sapo": sapo,
            "content": content
        }

        data.append(record)
        
    return data, miss
        


    