# -*- coding: utf-8 -*-

import os
from tavily import TavilyClient
from dotenv import load_dotenv, find_dotenv

load_dotenv(find_dotenv())

def get_attractions(city: str, weather: str) -> str:
    """
    根据城市和天气，使用Tavily Search API搜索并返回优化后的景点推荐。
    """
    # 1. 从环境变量中读取API密钥
    tavily_api_key = os.getenv("TAVILY_API_KEY")
    if not tavily_api_key:
        return "错误:未配置TAVILY_API_KEY环境变量。"

    # 2. 初始化Tavily客户端
    tavily = TavilyClient(api_key=tavily_api_key)

    # 3. 构造一个精确的查询
    query = f"'{city}' 在'{weather}'天气下最值得去的旅游景点推荐及理由"
    try:
        # 4. 调用API，include_answer=True会返回一个综合性的回答
        response = tavily.search(query, search_depth='basic', include_answer=True)
        # print("Tavily API Response:", response)  # 调试用
        # 5. Tavily返回的结果已经非常干净，可以直接使用
        ## response['answer'] 是一个基于所有搜索结果的总结性回答
        if response.get('answer'):
            return f"{city}在天气{weather}下的旅游景点推荐包括:\n{response['answer']}"
        
        ## 如果没有综合性回答，则格式化原始结果
        formatted_results = []
        for result in response.get("results", []):
            formatted_results.append(f"- {result['title']}: {result['content']}")
        if not formatted_results:
             return "抱歉，没有找到相关的旅游景点推荐。"
        return "根据搜索，为您找到以下信息:\n" + "\n".join(formatted_results)
    
    except Exception as e:
        return f"抱歉，Tavily无法获取{city}的旅游景点信息: {e}"