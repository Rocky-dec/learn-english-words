# 通过例句学习英语单词

一个基于 Web 的英语学习工具，通过例句帮助用户学习和记忆英语单词。

## 功能特点

- 📚 **丰富的例句库** - 包含 3250+ 条例句，覆盖四级、六级、托福、雅思词汇
- 🔍 **单词分类** - 支持按四级、六级、托福、雅思分类筛选单词
- 🎯 **高亮模式** - 一键高亮显示特定类别的单词
- 🔗 **单词链接** - 点击任意单词可跳转到 33台词网查看该单词在影视中的使用场景
- 🔎 **搜索功能** - 支持搜索特定单词或短语
- 📄 **导出功能** - 可将单词和例句导出为 CSV 格式

## 使用方法

1. 直接在浏览器中打开 `index.html` 文件
2. 或使用本地服务器运行：
   ```bash
   python3 -m http.server 8080
   ```
   然后访问 http://localhost:8080

## 文件说明

| 文件 | 说明 |
|------|------|
| `index.html` | 主页面 |
| `app.js` | 核心 JavaScript 逻辑 |
| `style.css` | 样式文件 |
| `data.json` | 单词分类数据 |
| `data_full_all_examples.json` | 完整例句数据 |

## 数据来源

- 单词分类：四六级、托福、雅思词汇表
- 例句：来自各类英语学习资料和影视字幕

## 技术栈

- HTML5
- CSS3
- Vanilla JavaScript
- 无需任何框架或构建工具

## 在线访问

GitHub Pages: https://rocky-dec.github.io/learn-english-words/

## License

MIT License
