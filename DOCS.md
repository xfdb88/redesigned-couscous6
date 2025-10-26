# 项目文档 (Project Documentation)

## 文档索引

本项目包含以下文档文件：

### 主要文档

1. **[README.md](README.md)** - 项目主文档
   - 功能介绍
   - 安装指南
   - 基础使用方法
   - API文档
   - 注意事项

2. **[EXAMPLES.md](EXAMPLES.md)** - 详细使用示例
   - 10个实用示例
   - 从基础到高级
   - 各种使用场景
   - 最佳实践建议

3. **[QUICKREF.md](QUICKREF.md)** - 快速参考指南
   - 快速开始
   - 核心类说明
   - 常用配置
   - 故障排除

### 代码文件

#### 核心模块 (scraper/)

- **web_scraper.py** - 主爬虫类
  - 负责HTTP请求
  - robots.txt检查
  - 请求延迟控制
  - 异常处理

- **parser.py** - 数据解析器
  - HTML解析
  - 提取标题、链接、内容
  - 提取元数据和图片
  - 查找翻页链接

- **output.py** - 输出处理器
  - JSON格式保存
  - CSV格式保存
  - 数据追加功能

- **pagination.py** - 翻页处理器
  - 自动翻页抓取
  - 编号页面抓取
  - 自定义翻页逻辑

#### 配置 (config/)

- **config.py** - 配置示例
  - 请求头配置
  - 代理设置
  - 延迟和超时设置
  - 示例URL列表

#### 示例脚本

- **main.py** - 主程序入口
  - 单页抓取示例
  - 多页抓取示例
  - 编号页面抓取示例

- **demo.py** - 演示脚本
  - 完整的工作示例
  - 展示所有核心功能
  - 可直接运行

#### 测试 (tests/)

- **test_scraper.py** - 单元测试
  - WebScraper类测试
  - DataParser类测试
  - OutputHandler类测试

## 快速导航

### 我想要...

**开始使用爬虫**
→ 阅读 [README.md](README.md) 的"安装"和"使用方法"部分

**查看使用示例**
→ 运行 `python demo.py` 或查看 [EXAMPLES.md](EXAMPLES.md)

**快速查找API**
→ 查看 [QUICKREF.md](QUICKREF.md)

**了解具体功能**
→ 查看 [README.md](README.md) 的"API文档"部分

**解决问题**
→ 查看 [QUICKREF.md](QUICKREF.md) 的"故障排除"部分

**定制配置**
→ 编辑 `config/config.py`

**运行测试**
→ `python -m unittest tests.test_scraper -v`

## 项目结构

```
.
├── README.md           # 主文档
├── EXAMPLES.md         # 使用示例
├── QUICKREF.md         # 快速参考
├── requirements.txt    # 依赖列表
├── main.py            # 主程序
├── demo.py            # 演示脚本
├── scraper/           # 核心模块
│   ├── web_scraper.py
│   ├── parser.py
│   ├── output.py
│   └── pagination.py
├── config/            # 配置文件
│   └── config.py
├── tests/             # 测试文件
│   └── test_scraper.py
└── data/              # 输出目录（自动创建）
```

## 开发指南

### 添加新功能

1. 在相应的模块中添加方法
2. 在 `tests/test_scraper.py` 中添加测试
3. 运行测试确保通过
4. 更新文档

### 贡献代码

1. Fork 项目
2. 创建功能分支
3. 提交更改
4. 推送到分支
5. 创建 Pull Request

### 报告问题

在 GitHub Issues 中报告：
- 描述问题
- 提供复现步骤
- 附上错误信息
- 说明环境信息（Python版本等）

## 常见问题 (FAQ)

**Q: 如何更改请求延迟？**
A: 在创建WebScraper时传入配置: `WebScraper({'delay': 2})`

**Q: 如何保存抓取的数据？**
A: 使用OutputHandler: `output.save_json(data, 'filename.json')`

**Q: 如何抓取多页？**
A: 使用PaginationHandler的scrape_pages或scrape_numbered_pages方法

**Q: 如何自定义请求头？**
A: 在配置中设置headers字段，参考config/config.py

**Q: 支持哪些数据格式？**
A: 支持JSON和CSV格式

**Q: 如何处理被封禁的情况？**
A: 增加延迟时间、更换User-Agent、使用代理

## 许可证

本项目采用 MIT 许可证 - 查看 [LICENSE](LICENSE) 文件了解详情

## 联系方式

- GitHub Issues: 报告问题和建议
- Pull Requests: 贡献代码

## 更新日志

### v1.0.0 (2025-10-18)
- ✅ 初始版本发布
- ✅ 核心爬虫功能
- ✅ 数据解析和输出
- ✅ 翻页支持
- ✅ 完整文档和示例
