<template>
  <div class="weather-app">
    <header class="app-header">
      <h1>🌤️ 智能天气查询系统</h1>
      <p>基于LLM Agent的智能天气服务</p>
    </header>
    
    <main class="app-main">
      <div class="query-section">
        <div class="input-group">
          <input 
            v-model="location" 
            placeholder="请输入城市名称，如：北京、上海..."
            @keyup.enter="getWeather"
            class="location-input"
          />
          <select v-model="queryType" class="query-select">
            <option value="current">当前天气</option>
            <option value="forecast">三日预报</option>
          </select>
          <button 
            @click="getWeather" 
            :disabled="loading"
            class="query-button"
          >
            <span v-if="loading">🔍 查询中...</span>
            <span v-else>🌤️ 查询天气</span>
          </button>
        </div>
      </div>
      
      <div v-if="result" class="result-section">
        <div class="result-card">
          <h3>📍 {{ result.location }} 天气信息</h3>
          <div class="weather-info">
            <pre>{{ result.weather_info }}</pre>
          </div>
          <div class="result-meta">
            <small>查询时间: {{ formatTimestamp(result.timestamp) }}</small>
          </div>
        </div>
      </div>
      
      <div v-if="error" class="error-section">
        <div class="error-card">
          <span class="error-icon">❌</span>
          <p>{{ error }}</p>
        </div>
      </div>
      
      <div v-if="!result && !error" class="welcome-section">
        <div class="welcome-card">
          <h3>欢迎使用智能天气查询</h3>
          <p>请输入城市名称查询当前天气或三日天气预报</p>
          <div class="feature-list">
            <div class="feature-item">
              <span>🌡️</span>
              <span>实时温度</span>
            </div>
            <div class="feature-item">
              <span>💧</span>
              <span>湿度信息</span>
            </div>
            <div class="feature-item">
              <span>💨</span>
              <span>风速风向</span>
            </div>
            <div class="feature-item">
              <span>📅</span>
              <span>三日预报</span>
            </div>
          </div>
        </div>
      </div>
    </main>
    
    <footer class="app-footer">
      <p>红岩网校 AI开发部 - 任务四考核项目</p>
    </footer>
  </div>
</template>

<script>
import axios from 'axios'

export default {
  name: 'WeatherApp',
  data() {
    return {
      location: '',
      queryType: 'current',
      result: null,
      error: '',
      loading: false
    }
  },
  computed: {
    API_BASE() {
      return import.meta.env.VITE_API_URL || 'http://localhost:8000'
    }
  },
  methods: {
    async getWeather() {
      if (!this.location.trim()) {
        this.error = '请输入城市名称'
        return
      }
      
      this.loading = true
      this.error = ''
      this.result = null
      
      try {
        const response = await axios.post(`${this.API_BASE}/api/weather`, {
          location: this.location,
          query_type: this.queryType
        })
        this.result = response.data
      } catch (err) {
        this.error = err.response?.data?.detail || '查询失败，请检查网络连接'
        console.error('API Error:', err)
      } finally {
        this.loading = false
      }
    },
    
    formatTimestamp(timestamp) {
      return new Date(timestamp).toLocaleString('zh-CN')
    }
  }
}
</script>

<style scoped>
.weather-app {
  min-height: 100vh;
  background: linear-gradient(135deg, #74b9ff 0%, #0984e3 100%);
  font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
}

.app-header {
  text-align: center;
  padding: 2rem 1rem;
  color: white;
}

.app-header h1 {
  margin: 0;
  font-size: 2.5rem;
  font-weight: 300;
}

.app-header p {
  margin: 0.5rem 0 0 0;
  opacity: 0.9;
  font-size: 1.1rem;
}

.app-main {
  max-width: 800px;
  margin: 0 auto;
  padding: 0 1rem 2rem;
}

.query-section {
  background: white;
  padding: 2rem;
  border-radius: 20px;
  box-shadow: 0 10px 30px rgba(0, 0, 0, 0.1);
  margin-bottom: 2rem;
}

.input-group {
  display: flex;
  gap: 1rem;
  align-items: center;
}

.location-input {
  flex: 1;
  padding: 1rem;
  border: 2px solid #e9ecef;
  border-radius: 10px;
  font-size: 1rem;
  transition: border-color 0.3s;
}

.location-input:focus {
  outline: none;
  border-color: #74b9ff;
}

.query-select {
  padding: 1rem;
  border: 2px solid #e9ecef;
  border-radius: 10px;
  font-size: 1rem;
  background: white;
}

.query-button {
  padding: 1rem 2rem;
  background: linear-gradient(135deg, #74b9ff, #0984e3);
  color: white;
  border: none;
  border-radius: 10px;
  font-size: 1rem;
  cursor: pointer;
  transition: transform 0.2s, box-shadow 0.2s;
}

.query-button:hover:not(:disabled) {
  transform: translateY(-2px);
  box-shadow: 0 5px 15px rgba(116, 185, 255, 0.4);
}

.query-button:disabled {
  opacity: 0.6;
  cursor: not-allowed;
  transform: none;
}

.result-section,
.error-section,
.welcome-section {
  margin-bottom: 1rem;
}

.result-card,
.error-card,
.welcome-card {
  background: white;
  padding: 2rem;
  border-radius: 20px;
  box-shadow: 0 10px 30px rgba(0, 0, 0, 0.1);
}

.result-card h3 {
  margin: 0 0 1rem 0;
  color: #2d3436;
  border-bottom: 2px solid #74b9ff;
  padding-bottom: 0.5rem;
}

.weather-info pre {
  white-space: pre-wrap;
  font-family: 'Consolas', 'Monaco', monospace;
  line-height: 1.6;
  color: #2d3436;
  margin: 0;
}

.result-meta {
  margin-top: 1rem;
  padding-top: 1rem;
  border-top: 1px solid #e9ecef;
  text-align: right;
  color: #636e72;
}

.error-card {
  display: flex;
  align-items: center;
  gap: 1rem;
  color: #d63031;
}

.error-icon {
  font-size: 1.5rem;
}

.welcome-card h3 {
  margin: 0 0 1rem 0;
  color: #2d3436;
  text-align: center;
}

.welcome-card p {
  text-align: center;
  color: #636e72;
  margin-bottom: 2rem;
}

.feature-list {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(150px, 1fr));
  gap: 1rem;
}

.feature-item {
  display: flex;
  flex-direction: column;
  align-items: center;
  padding: 1rem;
  background: #f8f9fa;
  border-radius: 10px;
  text-align: center;
}

.feature-item span:first-child {
  font-size: 2rem;
  margin-bottom: 0.5rem;
}

.app-footer {
  text-align: center;
  padding: 2rem 1rem;
  color: white;
  opacity: 0.8;
}

/* 响应式设计 */
@media (max-width: 768px) {
  .input-group {
    flex-direction: column;
  }
  
  .location-input,
  .query-select,
  .query-button {
    width: 100%;
  }
  
  .app-header h1 {
    font-size: 2rem;
  }
  
  .feature-list {
    grid-template-columns: repeat(2, 1fr);
  }
}
</style>