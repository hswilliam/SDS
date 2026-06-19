"""
AI模块 - 基于Azure OpenAI和Mistral的文件标签生成器

主要功能：
1. 自动为各种文件类型生成标签(文本、图片、PDF、DOCX等)
2. 提供AI聊天功能
3. 支持多种文件格式的文本提取和OCR

使用前需要设置环境变量：
- AZURE_OPENAI_API_KEY_JPE: Azure OpenAI API密钥
- AZURE_OPENAI_ENDPOINT_JPE: Azure OpenAI服务端点
- MISTRAL_API_KEY: Mistral API密钥

示例用法：
    # 自动为文件生成标签
    tags = auto_to_tag("example.pdf")
    
    # 为文本生成标签
    tags = text_to_tag("这是一段示例文本")
    
    # 为图片生成标签
    tags = image_to_tag("example.jpg")
    
    # AI聊天
    response = chat_message([{"role": "user", "content": "你好"}])
"""

import os
import base64
import logging
from pydantic import BaseModel
from mimetypes import guess_type
from openai import AzureOpenAI
from mistralai import Mistral


MISTRAL_API_KEY = ""

# 配置日志
logging.basicConfig(level = logging.INFO)
logger = logging.getLogger(__name__)

# 启动Azure OpenAI客户端
try:
    AzureOpenAI_client = AzureOpenAI(
        api_key = os.getenv("AZURE_OPENAI_API_KEY_JPE"), # 使用Japan East服务节点
        api_version = "2024-12-01-preview",
        azure_endpoint = "https://"+os.getenv("AZURE_OPENAI_ENDPOINT_JPE")+".services.ai.azure.com/"
    )

except Exception as e:
    logger.error(f"Failed to initialize Azure OpenAI client: {e}")
    AzureOpenAI_client = None


# 启动Mistral客户端
try:
    Mistral_client = Mistral(
        api_key = MISTRAL_API_KEY
    )

except Exception as e:
    logger.error(f"Failed to initialize Mistral client: {e}")
    
    Mistral_client = None

# Azure OpenAI的系统message
SYSTEM_MESSAGE = {
    "role": "system",
    "content": """
    The user will provide some text or images. Please output 4-7 tags for the text in JSON format. 
    """
}

# 用于记录标签数据
class FileTag(BaseModel):
    """
    文件标签模型
    用于定义AI返回的标签格式
    """

    tags: list[str]







# 从PDF文件中提取文本
def pdf_to_text(file_path):
    return ""
# def pdf_to_text(file_path):
#     """
#     使用Mistral的OCR模块从PDF文件中提取文本
    
#     参数:
#         file_path (str): PDF文件路径
        
#     返回:
#         str: 提取的文本内容
        
#     使用示例:
#         text = pdf_to_text("document.pdf")
#         print(text)
#     """

#     try:
#         # 检查Mistral是否可用
#         if not Mistral_client:
#             raise RuntimeError("Mistral client not initialized")
            
#         # Extract text from PDF
#         ocr_response = Mistral_client.ocr.process(
#             model="mistral-ocr-latest",
#             document={
#                 "type": "document_url",
#                 "document_url": local_image_to_data_url(file_path)
#             },
#             include_image_base64=False
#         )

#         text_content = "\n".join(page.markdown for page in ocr_response.pages)
#         return text_content
    
#     except Exception as e:
#         logger.error(f"Error processing PDF {file_path}: {e}")
#         return ""



# def pdf_to_tag(file_path):
#     """
#     为PDF文件生成标签
#     先使用OCR提取文本，再生成标签
    
#     参数:
#         file_path (str): PDF文件路径
        
#     返回:
#         list[str]: 生成的标签列表
        
#     使用示例:
#         tags = pdf_to_tag("research_paper.pdf")
#         print(tags)
#     """
#     try:
#         # Do document OCR
#         extracted_text = pdf_to_text(file_path)
#         if not extracted_text:
#             logger.warning(f"No text extracted from PDF {file_path}")
#             return []
#         return text_to_tag(extracted_text)
#     except Exception as e:
#         logger.error(f"Error processing PDF to tags {file_path}: {e}")
#         return []