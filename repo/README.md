# RoundTalk - 圆桌会议AI模拟器

🎭 **体验历史名人间的跨学科智慧对话**

基于OpenAI GPT的AI讨论模拟器，让历史上最伟大的思想家进行圆桌对话。

## ✨ 特性

- 🧠 **AI角色扮演** - 爱因斯坦、孔子、达芬奇、居里夫人等历史名人
- 💬 **多轮智能对话** - 基于OpenAI GPT-4的自然对话生成  
- 🎯 **跨学科讨论** - 科学家、哲学家、艺术家思想碰撞
- 🎛️ **实时控制** - 创建主题，选择参与者，观看讨论

## 🛠 技术栈

**后端**
- FastAPI - 现代Python Web框架
- OpenAI GPT-4 - AI对话引擎
- PostgreSQL - 数据存储 (可选)
- Redis - 缓存 (可选)

**前端**  
- React 18 + Vite - 现代前端框架
- Material-UI - 精美UI组件
- Axios - HTTP客户端

**部署**
- Docker Compose - 一键部署

## 🚀 快速开始

### 前置要求
- Docker & Docker Compose
- OpenAI API密钥

### 1. 克隆项目
```bash
git clone <repository-url>
cd roundtalk
```

### 2. 配置环境变量
```bash
cp .env.example .env
# 编辑.env文件，添加OpenAI API Key
vim .env
```

### 3. 启动服务
```bash
docker-compose up -d
```

### 4. 访问应用
- 前端: http://localhost:3000  
- 后端API: http://localhost:8000
- API文档: http://localhost:8000/docs

## 💻 本地开发

### 后端开发
```bash
cd backend
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
uvicorn main:app --reload
```

### 前端开发
```bash
cd frontend  
npm install
npm run dev
```

## 📚 使用指南

### 创建讨论
1. 输入讨论主题
2. 选择2-6个AI参与者  
3. 设置讨论轮数
4. 启动讨论

### 观看对话
- 实时查看AI角色对话
- 每个角色都有独特的人格和表达方式
- 支持多轮深入讨论

## 🎭 可用AI角色

- **爱因斯坦** (理论物理学) - 好奇心强，善用比喻
- **孔子** (哲学教育) - 言简意赅，引经据典
- **达芬奇** (艺术科学) - 跨领域思考，发现联系
- **居里夫人** (化学物理) - 严谨客观，注重证据

## 🎯 示例主题

- "人工智能对人类社会的影响"
- "艺术与科学的关系探讨" 
- "教育的本质和未来发展"
- "科技进步与人文精神的平衡"

## 🔧 环境变量

```bash
# OpenAI配置 (必填)
OPENAI_API_KEY=sk-your-openai-key

# 数据库 (可选)
DATABASE_URL=postgresql://...
POSTGRES_PASSWORD=roundtalk123

# Redis (可选)  
REDIS_URL=redis://localhost:6379

# 前端配置
VITE_API_URL=http://localhost:8000
```

## 📖 API文档

启动后访问 http://localhost:8000/docs 查看完整API文档。

### 主要端点
- `POST /api/v1/sessions` - 创建讨论会话
- `GET /api/v1/sessions` - 获取会话列表
- `POST /api/v1/sessions/{id}/start` - 开始讨论
- `GET /api/v1/sessions/{id}/messages` - 获取讨论消息

## 🤝 贡献

欢迎提交Issue和Pull Request！

## 📄 许可证

MIT License

---

**开启智慧对话之旅！** 🎭✨