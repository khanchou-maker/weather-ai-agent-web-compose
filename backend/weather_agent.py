import requests
import json
from datetime import datetime
from typing import Dict, Any

class WeatherAgent:
    def __init__(self):
        self.base_url = "https://devapi.qweather.com/v7"
        self.api_key = "a154c515ccaf015ad75c099518c7513e" 
    def get_weather(self, location: str, query_type: str = "current") -> str:
        """获取天气信息"""
        try:
            if query_type == "current":
                return self._get_current_weather(location)
            elif query_type == "forecast":
                return self._get_forecast(location)
            else:
                return "不支持的查询类型，请使用 'current' 或 'forecast'"
        except Exception as e:
            return f"获取天气信息时出错: {str(e)}"
    
    def _get_current_weather(self, location: str) -> str:
        """获取当前天气"""
        # 这里使用模拟数据，实际使用时请接入真实API
        weather_data = {
            "location": location,
            "temperature": "22°C",
            "condition": "晴朗",
            "humidity": "65%",
            "wind_speed": "15 km/h",
            "feels_like": "24°C",
            "update_time": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        }
        
        return f"""
📍 {weather_data['location']} 当前天气：
🌡️ 温度：{weather_data['temperature']}
🌤️ 天气状况：{weather_data['condition']}
💧 湿度：{weather_data['humidity']}
💨 风速：{weather_data['wind_speed']}
🤔 体感温度：{weather_data['feels_like']}
⏰ 更新时间：{weather_data['update_time']}
        """
    
    def _get_forecast(self, location: str) -> str:
        """获取天气预报"""
        forecast_data = {
            "location": location,
            "forecast": [
                {"day": "今天", "high": "25°C", "low": "18°C", "condition": "晴朗"},
                {"day": "明天", "high": "23°C", "low": "17°C", "condition": "多云"},
                {"day": "后天", "high": "21°C", "low": "16°C", "condition": "小雨"}
            ]
        }
        
        result = f"📍 {forecast_data['location']} 未来三天天气预报：\n"
        for day in forecast_data['forecast']:
            result += f"\n{day['day']}: 🌡️ {day['low']}~{day['high']} | {day['condition']}"
        
        return result

# 创建全局Agent实例
weather_agent = WeatherAgent()