from src.driver import get_driver
from src.crawler.list_crawler import crawl_disease_list
from src.utils.file_utils import save_json
from src.crawler.detail_disease_crawler import crawl_disease_detail
import json

def crawl_list():
    driver = get_driver()
    
    url = "https://suckhoedoisong.vn/tra-cuu-benh.htm"
    
    data = crawl_disease_list(driver, url)
    
    save_json(data, "./data/diseases.json")
    
    driver.quit()
    
def crawl_data_by_char(char):
    driver = get_driver()
    
    with open("./data/diseases.json", "r", encoding="utf-8") as f:
        diseases_data = json.load(f)
        
    for group in diseases_data:
        if group["char"] == char:
            print("Total post: ",len(group["diseases"]))
            curr = 0
            all_posts = []
            all_miss = []
            for disease in group["diseases"]:
                name = disease["name"]
                link = disease["link"]

                print("Crawling:", name)
                print("Access link: ", link)
                posts, miss = crawl_disease_detail(driver, link)
                if not posts:
                    print("Try again")
                    continue
            
                for p in posts:
                    p["disease"] = name
                    
                all_posts.extend(posts)
                all_miss.extend(miss)
                
                curr = curr + 1
                
                print(f"Crawling process: {curr} / {len(group["diseases"])}")
                    
            save_json(all_posts, f"./data/{char}_posts.json")
            print(f"Missing posts: {all_miss}")
            driver.quit()
                
            return
    
        
def crawl_all_detail():
    driver = get_driver()
    
    with open("./data/diseases.json", "r", encoding="utf-8") as f:
        diseases_data = json.load(f)

    all_posts = []
    
    miss_posts = []
    
    for group in diseases_data:

        for disease in group["diseases"]:

            name = disease["name"]
            link = disease["link"]

            print("Crawling:", name)
            print("Access link: ", link)
            posts = crawl_disease_detail(driver, link)
            if not posts:
                miss_posts.append(link)
                continue
            
            for p in posts:
                p["disease"] = name
                
            all_posts.extend(posts)
    
    save_json(all_posts, "./data/all_posts.json")
    
    driver.quit()
    print(miss_posts)

if __name__ == "__main__":
    # crawl_all_detail()
    crawl_data_by_char("A")
