# -*- coding: utf-8 -*-

import requests

def get_weather(city: str) -> str:
    """
    通过调用 wttr.in API 查询真实的天气信息。
    """
    url = f"https://wttr.in/{city}?format=j1"
    try:
        response = requests.get(url)

        response.raise_for_status()  # 检查请求是否成功

        data = response.json()
        current_condition = data['current_condition'][0]
        weather_desc = current_condition['weatherDesc'][0]['value']
        temperature = current_condition['temp_C']
        # 格式化成自然语言返回
        return f"{city}当前天气:{weather_desc}，气温{temperature}摄氏度"
    
    except requests.exceptions.RequestException as e:
        return f"无法获取{city}的天气信息: {e}"
    except (KeyError, IndexError) as e:
        return f"无法解析{city}的天气信息，可能是城市名称无效: {e}"