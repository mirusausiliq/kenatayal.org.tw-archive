import requests
import json

def fetch_wordpress_data(site_url):
    # WordPress 預設每頁回傳 10 篇，per_page=100 可以一次抓更多
    api_url = f"{site_url}/wp-json/wp/v2/posts?per_page=100"
    
    print(f"正在從 API 獲取資料: {api_url}")
    
    try:
        response = requests.get(api_url)
        response.raise_for_status()
        posts = response.json()
        
        cleaned_data = []
        for post in posts:
            # 提取我們需要的欄位
            item = {
                "id": post.get("id"),
                "date": post.get("date"),
                "link": post.get("link"),
                "title": post.get("title", {}).get("rendered"),
                # content 裡面會有 HTML 原始碼，可以用來精確提取文字
                "content_html": post.get("content", {}).get("rendered"),
                "slug": post.get("slug")
            }
            cleaned_data.append(item)
            
        # 儲存成一個統一的 JSON 檔
        with open('atayal_api_data.json', 'w', encoding='utf-8') as f:
            json.dump(cleaned_data, f, ensure_ascii=False, indent=4)
            
        print(f"成功！已儲存 {len(cleaned_data)} 篇文章到 atayal_api_data.json")
        
    except Exception as e:
        print(f"發生錯誤: {e}")

# 執行
fetch_wordpress_data("https://www.kenatayal.org.tw")