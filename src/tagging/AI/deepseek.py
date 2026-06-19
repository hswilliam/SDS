# 文件与路径操作
import os

# 数据格式处理
import json

# AI接口服务
from openai import OpenAI

DEEPSEEK_API_KEY = ""

def get_tags_from_text(text: str) -> list:
    """
    使用deepseek获取文本标签
    输入: 文本
    输出: 标签列表
    例子:
        输入: "File name: example.txt
               File content: Which is the highest mountain in the world? Mount Everest."
        输出: ["geography", "mountains", "world", "txt"]
    """
    
    client = OpenAI(
        api_key = DEEPSEEK_API_KEY,
        base_url = "https://api.deepseek.com",
    )
    
    system_prompt = """
    你是一个用于文件系统标签生成的 AI 接口，用于从文本中提取文本内容标签。
    当用户提供一段文本时，请从中提取最能代表文本内容的信息，并基于这些信息生成用于文件的搜索、分类和索引的标签。
    用户将提供一段文本，请基于文本内容生成 4-7 个【中文】标签，用于文件的搜索、分类和索引。
    标签应为简体中文、名词或短语形式，概括文本核心主题。

    请直接输出 JSON 对象本身。
    不要在 JSON 前后输出任何字符。

    示例输入：
    世界上最高的山是哪一座？是珠穆朗玛峰。

    示例 JSON 输出：
    {
        "tag": ["地理", "山脉", "世界", "珠穆朗玛峰", "文本"]
    }
    """
    
    response = client.chat.completions.create(
        model = "deepseek-chat",
        messages = [
            {
                "role": "system",
                "content": system_prompt
            },
            {
                "role": "user",
                "content": text
            }
        ],
        response_format = {"type": "json_object"}
    )
    
    return json.loads(response.choices[0].message.content or "{}").get("tag", [])
    
def get_tags_from_message(text: str) -> list:
    """
    使用deepseek从用户的自然语言中获取需要查找的标签并保证上下文关系
    输入: 文本
    输出：标签列表
    
    例子:
        text = "我需要查找python相关的文件"
        tags = get_deepseek_tags_from_text(text)
        print(tags)
    """
    client = OpenAI(
        api_key = DEEPSEEK_API_KEY,
        base_url = "https://api.deepseek.com",
    )

    system_prompt = """
    你是一个用于文件系统检索的 AI 接口，用于从文本中提取文本内容标签。
    当用户提供一段文本时，请理解并抽象其核心检索意图，并基于这些检索意图生成最有助于在文件系统中定位相关文件的检索标签。
    用户将提供一段文本，请基于文本内容生成 5 个【中文】标签，用于在文件系统中定位相关文件。
    标签应为简体中文、名词或短语形式，与用户请求高度相关，能够反映主要主题或关键词，便于文件搜索与分类。

    请直接输出 JSON 对象本身。
    不要在 JSON 前后输出任何字符。

    示例输入：
    帮我查找与泰山相关的文件。

    示例 JSON 输出：
    {
        "tag": ["地理", "山脉", "中国", "泰山", "旅游"]
    }
    """

    response = client.chat.completions.create(
        model = "deepseek-chat",
        messages = [
            {
                "role": "system",
                "content": system_prompt
            },
            {
                "role": "user",
                "content": text
            }
        ],
        response_format = {"type": "json_object"}
    )

    return json.loads(response.choices[0].message.content or "{}").get("tag", [])