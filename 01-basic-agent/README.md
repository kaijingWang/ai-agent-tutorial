# 基础AI Agent：天气查询助手

## 功能

一个简单的AI Agent，能够：
- 理解用户的天气查询需求
- 自动调用天气查询函数
- 返回友好的回复

## 核心技术

- OpenAI Function Calling
- 工具调用和结果处理
- 多轮对话管理

## 运行

```bash
# 设置API Key
export OPENAI_API_KEY="your-api-key"

# 安装依赖
pip install -r requirements.txt

# 运行
python main.py
```

## 示例对话

```
用户: 北京今天天气怎么样？
AI: 正在查询...
AI: 北京今天晴天，温度15-25℃，适合外出活动。

用户: 上海和深圳哪个城市天气更好？
AI: 正在查询...
AI: 上海今天多云，18-26℃；深圳有小雨，22-28℃。
    如果不想淋雨，建议选择上海。
```

## 扩展方向

1. 接入真实天气API（如OpenWeatherMap）
2. 添加更多工具（查股票、查新闻）
3. 实现记忆功能
4. 部署为Web服务

## 相关文章

[AI Agent完全指南：2026年最值得学习的技术](https://blog.csdn.net/wkj11250412)
