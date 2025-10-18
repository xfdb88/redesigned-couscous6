# 使用示例 (Usage Examples)

这个文档包含了更多详细的使用示例。

## 1. 基础使用 - 抓取单个页面

```python
from scraper.web_scraper import WebScraper
from scraper.parser import DataParser
from scraper.output import OutputHandler

# 创建配置
config = {
    'headers': {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
    },
    'delay': 2,  # 每次请求延迟2秒
    'timeout': 15,
    'respect_robots': True
}

# 初始化组件
scraper = WebScraper(config)
parser = DataParser()
output = OutputHandler('data')

try:
    # 抓取页面
    url = 'https://example.com'
    html = scraper.fetch(url)
    
    if html:
        # 解析数据
        data = parser.parse(html, url)
        
        # 显示信息
        print(f"标题: {data['title']}")
        print(f"链接数量: {len(data['links'])}")
        
        # 保存数据
        output.save_json(data, 'page_data.json')
        
finally:
    scraper.close()
```

## 2. 抓取多个指定URL

```python
from scraper.web_scraper import WebScraper
from scraper.parser import DataParser
from scraper.output import OutputHandler

urls = [
    'https://example.com/page1',
    'https://example.com/page2',
    'https://example.com/page3'
]

scraper = WebScraper()
parser = DataParser()
output = OutputHandler()

all_data = []

try:
    for url in urls:
        print(f"正在抓取: {url}")
        html = scraper.fetch(url)
        if html:
            data = parser.parse(html, url)
            all_data.append(data)
    
    # 保存所有数据
    output.save_json(all_data, 'all_pages.json')
    
finally:
    scraper.close()
```

## 3. 使用翻页功能抓取多页

```python
from scraper.web_scraper import WebScraper
from scraper.parser import DataParser
from scraper.pagination import PaginationHandler
from scraper.output import OutputHandler

scraper = WebScraper({'delay': 2})
parser = DataParser()
pagination = PaginationHandler(scraper, parser)
output = OutputHandler()

try:
    # 自动检测翻页链接
    all_data = pagination.scrape_pages(
        start_url='https://example.com/articles',
        max_pages=10
    )
    
    # 保存数据
    output.save_json(all_data, 'articles.json')
    
finally:
    scraper.close()
```

## 4. 抓取编号页面

```python
from scraper.web_scraper import WebScraper
from scraper.parser import DataParser
from scraper.pagination import PaginationHandler
from scraper.output import OutputHandler

scraper = WebScraper()
parser = DataParser()
pagination = PaginationHandler(scraper, parser)
output = OutputHandler()

try:
    # 抓取第1-20页
    all_data = pagination.scrape_numbered_pages(
        url_pattern='https://example.com/news/page/{}',
        start_page=1,
        end_page=20
    )
    
    # 收集所有链接
    all_links = []
    for page_data in all_data:
        all_links.extend(page_data.get('links', []))
    
    # 保存链接到CSV
    output.save_links_csv(all_links, 'news_links.csv')
    
finally:
    scraper.close()
```

## 5. 使用代理

```python
from scraper.web_scraper import WebScraper

# 配置代理
config = {
    'proxy': {
        'http': 'http://proxy.example.com:8080',
        'https': 'https://proxy.example.com:8080'
    },
    'delay': 1,
    'timeout': 20
}

scraper = WebScraper(config)

try:
    html = scraper.fetch('https://example.com')
    # 处理html...
finally:
    scraper.close()
```

## 6. 自定义数据提取

```python
from scraper.parser import DataParser
from bs4 import BeautifulSoup

parser = DataParser()

# 假设已经获取了html
html = """<html>...</html>"""

# 使用标准解析
data = parser.parse(html, 'https://example.com')

# 自定义提取
soup = BeautifulSoup(html, 'lxml')

# 提取特定元素
titles = soup.find_all('h2', class_='article-title')
for title in titles:
    print(title.get_text())

# 提取特定属性
prices = soup.find_all('span', class_='price')
for price in prices:
    print(price.get_text())
```

## 7. 追加数据到现有文件

```python
from scraper.output import OutputHandler

output = OutputHandler()

# 第一次保存
data1 = {'title': 'Page 1', 'content': '...'}
output.save_json(data1, 'results.json')

# 追加新数据
data2 = {'title': 'Page 2', 'content': '...'}
output.append_to_json(data2, 'results.json')

# 再次追加
data3 = {'title': 'Page 3', 'content': '...'}
output.append_to_json(data3, 'results.json')

# results.json 现在包含所有三个页面的数据
```

## 8. 处理异常和错误

```python
from scraper.web_scraper import WebScraper
from scraper.parser import DataParser
import logging

# 设置日志级别
logging.basicConfig(level=logging.INFO)

scraper = WebScraper()
parser = DataParser()

urls = ['https://example1.com', 'https://example2.com']

for url in urls:
    try:
        html = scraper.fetch(url)
        if html:
            data = parser.parse(html, url)
            print(f"成功抓取: {url}")
        else:
            print(f"无法获取: {url}")
    except Exception as e:
        print(f"处理 {url} 时出错: {e}")
        continue

scraper.close()
```

## 9. 自定义翻页逻辑

```python
from scraper.web_scraper import WebScraper
from scraper.parser import DataParser
from scraper.pagination import PaginationHandler

def custom_next_page_extractor(parsed_data):
    """
    自定义函数来提取下一页URL
    """
    # 假设下一页链接在特定位置
    links = parsed_data.get('links', [])
    for link in links:
        if 'next' in link['text'].lower() or '下一页' in link['text']:
            return link['url']
    return None

scraper = WebScraper()
parser = DataParser()
pagination = PaginationHandler(scraper, parser)

try:
    all_data = pagination.scrape_pages(
        start_url='https://example.com/page1',
        max_pages=5,
        next_page_extractor=custom_next_page_extractor
    )
finally:
    scraper.close()
```

## 10. 提取特定内容并保存到CSV

```python
from scraper.web_scraper import WebScraper
from scraper.parser import DataParser
from scraper.output import OutputHandler
from bs4 import BeautifulSoup

scraper = WebScraper()
parser = DataParser()
output = OutputHandler()

# 抓取页面
html = scraper.fetch('https://example.com/products')

# 自定义解析产品信息
soup = BeautifulSoup(html, 'lxml')
products = []

for item in soup.find_all('div', class_='product'):
    product = {
        'name': item.find('h3').get_text() if item.find('h3') else '',
        'price': item.find('span', class_='price').get_text() if item.find('span', class_='price') else '',
        'description': item.find('p').get_text() if item.find('p') else ''
    }
    products.append(product)

# 保存到CSV
output.save_csv(products, 'products.csv', fieldnames=['name', 'price', 'description'])

scraper.close()
```

## 注意事项

1. **遵守法律**: 确保你有权限抓取目标网站的内容
2. **尊重robots.txt**: 默认配置会自动检查并遵守robots.txt
3. **适当延迟**: 使用合理的延迟时间（建议至少1秒）
4. **错误处理**: 始终使用try-except处理可能的异常
5. **资源管理**: 使用完scraper后记得调用close()方法
6. **测试**: 先用小规模测试，确保代码正确后再大规模抓取

## 配置建议

### 基础爬取
```python
config = {
    'delay': 1,
    'timeout': 10,
    'respect_robots': True
}
```

### 需要隐蔽的爬取
```python
config = {
    'headers': {
        'User-Agent': 'Mozilla/5.0...',
        'Accept': 'text/html,application/xhtml+xml...',
        'Accept-Language': 'zh-CN,zh;q=0.9,en;q=0.8',
        'Referer': 'https://www.google.com/'
    },
    'delay': 3,  # 更长的延迟
    'timeout': 15
}
```

### 大规模抓取
```python
config = {
    'delay': 2,
    'timeout': 20,
    'respect_robots': True
}
# 建议添加随机延迟、轮换User-Agent等
```
