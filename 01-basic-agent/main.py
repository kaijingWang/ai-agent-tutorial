"""
基础AI Agent示例：天气查询助手
配套文章：AI Agent完全指南
"""
import openai
import os

# 配置API（从环境变量读取）
openai.api_key = os.getenv("OPENAI_API_KEY", "your-api-key-here")

def get_weather(city):
    """
    获取天气信息（示例函数）
    实际应用中应调用真实的天气API
    """
    # 模拟天气数据
    weather_data = {
        "北京": "晴天，15-25℃",
        "上海": "多云，18-26℃",
        "深圳": "小雨，22-28℃",
        "广州": "阴天，20-27℃"
    }
    return weather_data.get(city, f"{city}天气信息暂无")

# 定义工具
tools = [
    {
        "type": "function",
        "function": {
            "name": "get_weather",
            "description": "获取指定城市的天气信息",
            "parameters": {
                "type": "object",
                "properties": {
                    "city": {
                        "type": "string",
                        "description": "城市名称，如：北京、上海"
                    }
                },
                "required": ["city"]
            }
        }
    }
]

class WeatherAgent:
    """天气查询AI Agent"""
    
    def __init__(self):
        self.messages = []
        self.tools_map = {
            "get_weather": get_weather
        }
    
    def chat(self, user_input):
        """处理用户输入"""
        print(f"\n用户: {user_input}")
        
        # 添加用户消息
        self.messages.append({"role": "user", "content": user_input})
        
        # 调用AI
        response = openai.chat.completions.create(
            model="gpt-4o-mini",
            messages=self.messages,
            tools=tools
        )
        
        message = response.choices[0].message
        
        # 如果AI要调用工具
        if message.tool_calls:
            print("AI: 正在查询...")
            
            for tool_call in message.tool_calls:
                function_name = tool_call.function.name
                arguments = eval(tool_call.function.arguments)
                
                # 执行工具
                if function_name in self.tools_map:
                    result = self.tools_map[function_name](**arguments)
                    
                    # 把结果返回给AI
                    self.messages.append({
                        "role": "tool",
                        "tool_call_id": tool_call.id,
                        "content": result
                    })
            
            # 再次调用AI，生成最终回复
            response = openai.chat.completions.create(
                model="gpt-4o-mini",
                messages=self.messages
            )
            message = response.choices[0].message
        
        # 保存AI回复
        self.messages.append(message)
        
        print(f"AI: {message.content}")
        return message.content

def main():
    """主函数"""
    print("=" * 50)
    print("天气查询AI Agent")
    print("输入 'quit' 退出")
    print("=" * 50)
    
    agent = WeatherAgent()
    
    # 测试对话
    test_queries = [
        "北京今天天气怎么样？",
        "上海和深圳哪个城市天气更好？",
        "谢谢"
    ]
    
    for query in test_queries:
        agent.chat(query)
    
    print("\n" + "=" * 50)
    print("演示结束")
    print("=" * 50)

if __name__ == "__main__":
    main()
