from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from datetime import datetime
import uvicorn

from weather_agent import weather_agent

app = FastAPI(
    title="智能天气查询服务",
    description="基于任务三天气查询Agent的Web服务",
    version="1.0.0"
)

# CORS配置
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # 生产环境应该限制具体域名
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class WeatherRequest(BaseModel):
    location: str
    query_type: str = "current"  # current/forecast

class WeatherResponse(BaseModel):
    location: str
    weather_info: str
    timestamp: str
    success: bool

@app.post("/api/weather", response_model=WeatherResponse)
async def get_weather(request: WeatherRequest):
    try:
        # 调用天气Agent
        weather_result = weather_agent.get_weather(
            location=request.location,
            query_type=request.query_type
        )
        
        return WeatherResponse(
            location=request.location,
            weather_info=weather_result,
            timestamp=datetime.now().isoformat(),
            success=True
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/health")
async def health_check():
    return {
        "status": "healthy", 
        "service": "weather-agent-api",
        "timestamp": datetime.now().isoformat()
    }

@app.get("/")
async def root():
    return {
        "message": "智能天气查询服务",
        "version": "1.0.0",
        "endpoints": {
            "health_check": "/health",
            "weather_query": "/api/weather"
        }
    }

if __name__ == "__main__":
    uvicorn.run(
        "main:app", 
        host="0.0.0.0", 
        port=8000, 
        reload=True  # 开发模式
    )