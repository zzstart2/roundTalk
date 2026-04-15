import React from 'react'

function App() {
  return (
    <div style={{ padding: '20px', fontFamily: 'Arial, sans-serif' }}>
      <h1>🎭 RoundTalk - 圆桌会议AI模拟器</h1>
      <p>欢迎使用RoundTalk！这里将展示AI角色间的智慧对话。</p>
      
      <div style={{ 
        background: '#f5f5f5', 
        padding: '20px', 
        borderRadius: '8px', 
        margin: '20px 0' 
      }}>
        <h3>🚀 快速开始</h3>
        <ol>
          <li>配置 <code>.env</code> 文件中的 <code>OPENAI_API_KEY</code></li>
          <li>运行 <code>docker-compose up -d</code></li>
          <li>访问 <a href="http://localhost:8000/docs">API文档</a></li>
        </ol>
      </div>

      <div style={{ 
        background: '#e3f2fd', 
        padding: '20px', 
        borderRadius: '8px' 
      }}>
        <h3>🎭 可用AI角色</h3>
        <ul>
          <li><strong>爱因斯坦</strong> - 理论物理学家，善用比喻</li>
          <li><strong>孔子</strong> - 哲学家，言简意赅</li>
          <li><strong>达芬奇</strong> - 艺术家和发明家，跨领域思维</li>
          <li><strong>居里夫人</strong> - 化学家，严谨客观</li>
        </ul>
      </div>

      <p style={{ marginTop: '30px', color: '#666' }}>
        前端界面开发中... 请访问 <a href="http://localhost:8000/docs">后端API文档</a> 测试功能
      </p>
    </div>
  )
}

export default App