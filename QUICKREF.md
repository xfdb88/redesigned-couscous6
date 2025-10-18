# 快速参考指南 (Quick Reference Guide)

## 快速开始

### 1. 安装
```bash
pip install -r requirements.txt
```

### 2. 运行演示
```bash
python demo.py
```

### 3. 修改main.py开始抓取
```bash
python main.py
```

## 核心类 (Core Classes)

### WebScraper - 网页抓取器

```python
from scraper.web_scraper import WebScraper

scraper = WebScraper({
    'delay': 1,           # 请求延迟（秒）
    'timeout': 10,        # 超时时间（秒）
    'respect_robots': True # 是否遵守robots.txt
})

html = scraper.fetch('https://example.com')
scraper.close()
```

### DataParser - 数据解析器

```python
from scraper.parser import DataParser

parser = DataParser('lxml')  # 或 'html.parser', 'html5lib'
data = parser.parse(html, base_url='https://example.com')

# data 包含:
# - title: 页面标题
# - links: 所有链接
# - content: 主要内容
# - meta: 元数据
# - headings: 标题标签
# - images: 图片
```

### OutputHandler - 输出处理器

```python
from scraper.output import OutputHandler

output = OutputHandler('data')  # 输出目录

# 保存JSON
output.save_json(data, 'result.json')

# 保存CSV
output.save_csv(list_of_dicts, 'output.csv')

# 保存链接
output.save_links_csv(links, 'links.csv')
```

### PaginationHandler - 翻页处理器

```python
from scraper.pagination import PaginationHandler

pagination = PaginationHandler(scraper, parser)

# 自动翻页
all_data = pagination.scrape_pages(
    start_url='https://example.com/page1',
    max_pages=5
)

# 编号页面
all_data = pagination.scrape_numbered_pages(
    url_pattern='https://example.com/page/{}',
    start_page=1,
    end_page=10
)
```

## 常用配置

### 基础配置
```python
config = {
    'delay': 1,
    'timeout': 10,
    'respect_robots': True
}
```

### 带请求头
```python
config = {
    'headers': {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
    },
    'delay': 2,
    'timeout': 15
}
```

### 带代理
```python
config = {
    'proxy': {
        'http': 'http://proxy:8080',
        'https': 'https://proxy:8080'
    },
    'delay': 1
}
```

## 常见任务

### 抓取单页
```python
scraper = WebScraper()
parser = DataParser()
output = OutputHandler()

html = scraper.fetch(url)
data = parser.parse(html, url)
output.save_json(data)

scraper.close()
```

### 抓取多页
```python
scraper = WebScraper()
parser = DataParser()
pagination = PaginationHandler(scraper, parser)
output = OutputHandler()

all_data = pagination.scrape_pages(start_url, max_pages=10)
output.save_json(all_data)

scraper.close()
```

### 提取特定元素
```python
from bs4 import BeautifulSoup

soup = BeautifulSoup(html, 'lxml')
items = soup.find_all('div', class_='item')

results = []
for item in items:
    results.append({
        'title': item.find('h3').text,
        'link': item.find('a')['href']
    })
```

## 数据结构

### 解析后的数据结构
```python
{
    'title': '页面标题',
    'links': [
        {'url': 'http://...', 'text': '链接文本'},
        ...
    ],
    'content': '主要内容文本',
    'meta': {
        'description': '...',
        'keywords': '...'
    },
    'headings': {
        'h1': ['标题1', ...],
        'h2': ['标题2', ...],
        ...
    },
    'images': [
        {'src': 'http://...', 'alt': '图片描述'},
        ...
    ]
}
```

## 最佳实践

1. **始终设置延迟** - 至少1秒
2. **使用try-except** - 处理网络错误
3. **检查robots.txt** - 尊重网站规则
4. **关闭连接** - 使用完调用close()
5. **测试先行** - 先小规模测试
6. **保存进度** - 定期保存已抓取数据
7. **日志记录** - 记录抓取过程

## 故障排除

### 连接超时
增加timeout值:
```python
config = {'timeout': 30}
```

### 被封禁
- 增加延迟时间
- 更换User-Agent
- 使用代理
- 减少并发请求

### 解析失败
- 检查HTML结构
- 尝试不同的parser: 'lxml', 'html.parser'
- 查看实际HTML源代码

### robots.txt阻止
```python
config = {'respect_robots': False}  # 仅在确定合法时使用
```

## 文件说明

- `scraper/web_scraper.py` - 核心爬虫类
- `scraper/parser.py` - HTML解析
- `scraper/output.py` - 数据输出
- `scraper/pagination.py` - 翻页处理
- `config/config.py` - 配置示例
- `main.py` - 主程序示例
- `demo.py` - 演示脚本
- `tests/test_scraper.py` - 测试文件

## 运行测试

```bash
python -m unittest tests.test_scraper -v
```

## 更多帮助

查看详细示例: [EXAMPLES.md](EXAMPLES.md)
查看README: [README.md](README.md)
