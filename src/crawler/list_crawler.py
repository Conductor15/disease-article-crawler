from selenium.webdriver.common.by import By


def crawl_disease_list(driver, url):
    driver.get(url)

    container = driver.find_elements(By.XPATH, "//div[@class='list__dsb']")
    boxes = container[0].find_elements(By.XPATH, ".//div[@class='box-item']")

    data = []

    for box in boxes:

        title = box.find_elements(By.XPATH, ".//div[@class='title']")
        char = title[0].text.strip()

        diseases = box.find_elements(By.XPATH, ".//a[@class='item']")

        pair_data = []

        for d in diseases:

            pair_data.append({
                "name": d.text,
                "link": d.get_attribute("href")
            })

        data.append({
            "char": char,
            "diseases": pair_data
        })

    return data