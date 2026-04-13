# RoundTalk - 圆桌会议AI模拟器

🎭 **体验历史名人之间的跨学科智慧对话**

RoundTalk是一个基于OpenAI API的创新AI应用，能够模拟历史名人之间的智慧对话。观看爱因斯坦与孔子探讨科学与哲学，或让达芬奇与居里夫人交流艺术与科学的关系。

## ✨ 特色功能

- 🧠 **AI名人角色**: 精心设计的历史名人AI角色，包含真实的性格特征和专业背景
- 💬 **智能对话**: 基于OpenAI GPT-4的多轮对话，每个角色都有独特的思维方式和表达风格  
- 🎯 **跨学科讨论**: 科学家、哲学家、艺术家等不同领域专家的思想碰撞
- 🎛️ **灵活配置**: 自定义讨论主题、参与者组合、讨论轮数
- 📱 **现代界面**: 基于Material-UI的现代化React界面
- 🐳 **容器化部署**: Docker支持，一键启动

## 🎭 内置AI角色

**科学家**
- 🧠 阿尔伯特·爱因斯坦 (理论物理学)
- ⚛️ 玛丽·居里 (化学、物理学)

**哲学家**  
- 📜 孔子 (儒家哲学)
- 🤔 苏格拉底 (古希腊哲学)

**艺术家**
- 🎨 列奥纳多·达·芬奇 (文艺复兴全才)

**政治家**
- 🕊️ 圣雄甘地 (和平主义领袖)

## 🛠 技术栈

### 后端
- **FastAPI** - 现代Python Web框架
- **OpenAI API** - GPT-4驱动的AI对话
- **Pydantic** - 数据验证和序列化
- **Redis** - 缓存和会话存储 (可选)

### 前端  
- **React 18** - 现代React框架
- **Vite** - 快速构建工具
- **Material-UI** - Google Material Design组件库
- **Axios** - HTTP客户端

### 部署
- **Docker** - 容器化部署
- **Docker Compose** - 多服务编排

## 🚀 快速开始

### 前置要求
- Docker 和 Docker Compose
- OpenAI API Key

### 1. 克隆项目
```bash
git clone <repository-url>
cd roundtalk
```

### 2. 配置环境变量
```bash
cp .env.example .env
# 编辑 .env 文件，设置你的 OPENAI_API_KEY
```

### 3. 启动服务
```bash
docker-compose up -d
```

### 4. 访问应用
- **前端界面**: http://localhost:3000
- **后端API**: http://localhost:8000  
- **API文档**: http://localhost:8000/docs

## 💻 本地开发

### 后端开发
```bash
cd backend
pip install -r requirements.txt
uvicorn main:app --reload
```

### 前端开发  
```bash
cd frontend
npm install
npm run dev
```

## 📚 API文档

启动后端服务后访问 http://localhost:8000/docs 查看完整API文档

### 核心接口

```
POST /api/v1/roundtable/sessions           # 创建讨论会话
GET  /api/v1/roundtable/sessions           # 获取会话列表
POST /api/v1/roundtable/sessions/{id}/start # 开始AI讨论
GET  /api/v1/roundtable/sessions/{id}/messages # 获取讨论消息
GET  /api/v1/roundtable/participants       # 获取可用AI角色
```

## 🎯 使用示例

1. **创建讨论**: 选择感兴趣的话题，如"人工智能的伦理思考"
2. **选择参与者**: 挑选2-6个不同领域的AI角色参与讨论
3. **设置轮数**: 配置讨论的深度，建议3-5轮
4. **开始对话**: 点击开始，观看AI角色之间的智慧交锋
5. **实时观看**: 消息会实时更新，展现动态的思想碰撞过程

## 🔧 配置说明

### 环境变量

```bash
# 必填
OPENAI_API_KEY=your-api-key        # OpenAI API密钥

# 可选
OPENAI_MODEL=gpt-4                 # 使用的AI模型
MAX_TOKENS=300                     # 单次回复最大长度
TEMPERATURE=0.8                    # AI创造性水平 (0.0-1.0)
MAX_PARTICIPANTS=6                 # 最大参与者数量
MAX_ROUNDS=10                      # 最大讨论轮数
```

### AI角色定制

每个AI角色包含以下要素：
- **基础信息**: 姓名、领域、时代、国籍
- **性格特征**: 个性标签数组
- **专业领域**: 专业知识范围  
- **说话风格**: 表达方式和语言特点

可以通过修改 `backend/services/engine.py` 中的 `_initialize_participants()` 方法来添加新角色。

## 📈 扩展功能

- [ ] 更多历史名人角色
- [ ] 实时语音对话
- [ ] 讨论总结生成
- [ ] 对话导出功能
- [ ] 多语言支持
- [ ] WebSocket实时推送
- [ ] 用户系统和讨论历史

## 🤝 贡献指南

欢迎贡献新的AI角色、功能改进或bug修复：

1. Fork 项目
2. 创建特性分支 (`git checkout -b feature/new-character`)
3. 提交更改 (`git commit -am 'Add Einstein character'`)
4. 推送分支 (`git push origin feature/new-character`) 
5. 创建Pull Request

## 📄 许可证

本项目采用 MIT 许可证。详见 [LICENSE](LICENSE) 文件。

## 🙏 致谢

- OpenAI 提供强大的GPT-4 API
- 所有为人类文明做出贡献的历史名人
- React 和 FastAPI 开源社区

## 📞 支持

- 📖 **文档**: 查看 `/docs` API文档
- 🐛 **问题反馈**: 通过 GitHub Issues 报告
- 💬 **讨论交流**: GitHub Discussions

---

**让历史的智慧在AI时代重新绽放光芒 ✨**