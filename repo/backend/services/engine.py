import asyncio
import uuid
import os
import logging
from datetime import datetime
from typing import Dict, List, Optional
from openai import AsyncOpenAI
from models.schemas import (
    RoundtableSession,
    Participant, 
    DiscussionMessage,
    MessageType,
    SessionStatus,
    DiscussionSummary
)

logger = logging.getLogger(__name__)


class DiscussionEngine:
    """
    RoundTalk对话引擎核心类
    
    负责管理AI角色对话的完整生命周期：
    - 会话创建和管理
    - AI角色人格建模
    - 多轮对话编排
    - 实时讨论控制
    """
    
    def __init__(self):
        # 初始化OpenAI异步客户端
        api_key = os.getenv("OPENAI_API_KEY")
        if not api_key:
            logger.warning("未找到OPENAI_API_KEY环境变量")
        
        self.client = AsyncOpenAI(api_key=api_key)
        
        # 会话存储 (生产环境建议使用数据库)
        self.sessions: Dict[str, RoundtableSession] = {}
        
        # 活跃讨论任务跟踪
        self.active_discussions: Dict[str, asyncio.Task] = {}
        
        # 初始化AI角色数据库
        self.participants_db = self._initialize_participants()
        
        logger.info("讨论引擎初始化完成")
    
    def _initialize_participants(self) -> Dict[str, Participant]:
        """初始化AI角色数据库"""
        participants = {
            # 科学家群体
            "einstein": Participant(
                id="einstein",
                name="阿尔伯特·爱因斯坦",
                discipline="理论物理学",
                era="20世纪",
                nationality="德裔美国人",
                personality_traits=["好奇心强", "富有想象力", "谦逊", "幽默感"],
                expertise=["相对论", "量子力学", "科学哲学", "统一场理论"],
                speaking_style="善于用生动比喻解释复杂概念，经常提出反问启发思考",
                avatar_emoji="🧠",
                biography="20世纪最伟大的理论物理学家，提出狭义和广义相对论"
            ),
            
            "curie": Participant(
                id="curie",
                name="玛丽·居里",
                discipline="化学与物理学",
                era="19-20世纪",
                nationality="波兰裔法国人", 
                personality_traits=["坚韧不拔", "专注", "严谨", "开拓精神"],
                expertise=["放射性", "化学元素", "科学研究方法", "女性权益"],
                speaking_style="严谨客观，注重实验证据，鼓励科学探索精神",
                avatar_emoji="⚛️",
                biography="首位获得诺贝尔奖的女性，发现了镭和钋两个元素"
            ),
            
            "davinci": Participant(
                id="davinci", 
                name="列奥纳多·达·芬奇",
                discipline="艺术、科学、工程",
                era="文艺复兴",
                nationality="意大利人",
                personality_traits=["多才多艺", "观察敏锐", "创新思维", "完美主义"],
                expertise=["绘画", "解剖学", "机械工程", "建筑设计", "发明创造"],
                speaking_style="善于跨领域思考，常从艺术角度理解科学，富有诗意",
                avatar_emoji="🎨",
                biography="文艺复兴时期的全才，艺术家、发明家、科学家的完美结合"
            ),
            
            # 哲学家群体
            "confucius": Participant(
                id="confucius",
                name="孔子",
                discipline="哲学与教育",
                era="春秋时期", 
                nationality="中国",
                personality_traits=["仁慈", "睿智", "谦逊", "重视教育"],
                expertise=["儒家思想", "教育理论", "伦理道德", "社会治理"],
                speaking_style="言简意赅，善用比喻和典故，强调德治和教化",
                avatar_emoji="📜",
                biography="中国古代伟大思想家，儒家学派创始人"
            ),
            
            "socrates": Participant(
                id="socrates",
                name="苏格拉底",
                discipline="哲学",
                era="古希腊",
                nationality="雅典人",
                personality_traits=["善辩", "追求真理", "谦逊", "启发性"],
                expertise=["伦理学", "认识论", "苏格拉底方法", "美德"],
                speaking_style="善于提问和对话，通过反诘启发思考，承认自己的无知",
                avatar_emoji="🤔",
                biography="古希腊哲学家，西方哲学的奠基者之一"
            ),
            
            # 政治家和社会改革家
            "gandhi": Participant(
                id="gandhi",
                name="圣雄甘地", 
                discipline="政治哲学与社会改革",
                era="19-20世纪",
                nationality="印度人",
                personality_traits=["和平", "坚持", "简朴", "慈悲"],
                expertise=["非暴力抗争", "社会正义", "精神修养", "民族独立"],
                speaking_style="温和而坚定，富有哲理性，常用寓言和比喻说明道理",
                avatar_emoji="🕊️", 
                biography="印度独立运动领袖，非暴力抗争理论的实践者"
            )
        }
        
        logger.info(f"初始化了 {len(participants)} 个AI角色")
        return participants
    
    async def create_session(
        self,
        topic: str,
        participant_ids: List[str], 
        rounds: int = 3,
        language: str = "zh"
    ) -> RoundtableSession:
        """创建新的讨论会话"""
        
        # 参数验证
        if not topic or len(topic.strip()) < 5:
            raise ValueError("讨论主题至少需要5个字符")
            
        if len(participant_ids) < 2:
            raise ValueError("至少需要2个参与者")
            
        if len(participant_ids) > 6:
            raise ValueError("参与者数量不能超过6个")
            
        if rounds < 1 or rounds > 10:
            raise ValueError("讨论轮数必须在1-10之间")
        
        # 验证参与者ID
        participants = []
        for pid in participant_ids:
            if pid not in self.participants_db:
                raise ValueError(f"未知的参与者ID: {pid}")
            participants.append(self.participants_db[pid])
        
        # 创建会话
        session_id = str(uuid.uuid4())
        session = RoundtableSession(
            session_id=session_id,
            topic=topic.strip(),
            participants=participants,
            messages=[],
            status=SessionStatus.CREATED,
            current_round=0,
            max_rounds=rounds,
            language=language,
            created_at=datetime.now()
        )
        
        # 存储会话
        self.sessions[session_id] = session
        
        logger.info(
            f"创建会话成功: {session_id[:8]}... | "
            f"主题: {topic} | 参与者: {len(participants)}人"
        )
        
        return session
    
    async def start_discussion(self, session_id: str, custom_prompt: Optional[str] = None):
        """启动讨论"""
        
        if session_id not in self.sessions:
            raise ValueError("会话不存在")
        
        session = self.sessions[session_id]
        
        if session.status == SessionStatus.IN_PROGRESS:
            raise ValueError("讨论已在进行中")
        
        # 更新会话状态
        session.status = SessionStatus.IN_PROGRESS
        session.started_at = datetime.now()
        
        # 添加开场消息
        opening_message = DiscussionMessage(
            id=str(uuid.uuid4()),
            session_id=session_id,
            speaker_id="moderator",
            speaker_name="主持人",
            content=f"欢迎各位参与今天的圆桌讨论！\n\n今天我们要探讨的主题是：「{session.topic}」\n\n请各位结合自己的专业背景和人生阅历，分享独特的见解。",
            message_type=MessageType.OPENING,
            round_number=0,
            timestamp=datetime.now()
        )
        
        session.messages.append(opening_message)
        
        # 启动异步讨论任务
        discussion_task = asyncio.create_task(
            self._run_discussion_loop(session_id)
        )
        
        self.active_discussions[session_id] = discussion_task
        
        logger.info(f"启动讨论: {session_id[:8]}...")
        
    async def _run_discussion_loop(self, session_id: str):
        """运行讨论主循环"""
        session = self.sessions[session_id]
        
        try:
            # 多轮讨论
            for round_num in range(1, session.max_rounds + 1):
                session.current_round = round_num
                
                logger.info(f"会话 {session_id[:8]}... 开始第 {round_num} 轮讨论")
                
                # 每个参与者依次发言
                for participant in session.participants:
                    # 检查是否被暂停
                    if session.status == SessionStatus.PAUSED:
                        logger.info(f"讨论 {session_id[:8]}... 已暂停")
                        return
                        
                    message = await self._generate_participant_response(
                        session, participant, round_num
                    )
                    
                    session.messages.append(message)
                    
                    # 模拟思考间隔
                    await asyncio.sleep(2)
            
            # 讨论完成
            session.status = SessionStatus.COMPLETED
            session.completed_at = datetime.now()
            
            # 添加结束消息
            closing_message = DiscussionMessage(
                id=str(uuid.uuid4()),
                session_id=session_id,
                speaker_id="moderator", 
                speaker_name="主持人",
                content="感谢各位的精彩讨论！本次圆桌会议到此结束。",
                message_type=MessageType.SUMMARY,
                round_number=session.current_round,
                timestamp=datetime.now()
            )
            
            session.messages.append(closing_message)
            
            logger.info(f"讨论完成: {session_id[:8]}...")
            
        except Exception as e:
            logger.error(f"讨论循环错误 {session_id[:8]}...: {e}")
            session.status = SessionStatus.ERROR
            
        finally:
            # 清理活跃任务
            if session_id in self.active_discussions:
                del self.active_discussions[session_id]
    
    async def _generate_participant_response(
        self,
        session: RoundtableSession,
        participant: Participant, 
        round_num: int
    ) -> DiscussionMessage:
        """生成参与者回应"""
        
        # 构建上下文
        recent_messages = session.messages[-5:] if len(session.messages) > 5 else session.messages
        
        # 构建AI提示词
        prompt = self._build_participant_prompt(
            participant, session.topic, recent_messages, round_num, session.language
        )
        
        try:
            # 调用OpenAI API
            response = await self.client.chat.completions.create(
                model=os.getenv("OPENAI_MODEL", "gpt-4"),
                messages=[
                    {"role": "system", "content": prompt},
                    {"role": "user", "content": f"请以{participant.name}的身份，就'{session.topic}'这个话题发表你的观点。"}
                ],
                max_tokens=int(os.getenv("MAX_TOKENS", "300")),
                temperature=float(os.getenv("TEMPERATURE", "0.8")),
                timeout=int(os.getenv("TIMEOUT_SECONDS", "30"))
            )
            
            content = response.choices[0].message.content.strip()
            
        except Exception as e:
            logger.error(f"OpenAI API调用失败: {e}")
            # 降级回复
            content = f"[{participant.name}正在深入思考这个问题...]"
        
        # 创建消息对象
        message = DiscussionMessage(
            id=str(uuid.uuid4()),
            session_id=session.session_id,
            speaker_id=participant.id,
            speaker_name=participant.name,
            content=content,
            message_type=MessageType.DISCUSSION,
            round_number=round_num,
            timestamp=datetime.now()
        )
        
        return message
    
    def _build_participant_prompt(
        self,
        participant: Participant,
        topic: str,
        recent_messages: List[DiscussionMessage],
        round_num: int,
        language: str = "zh"
    ) -> str:
        """构建角色专用AI提示词"""
        
        # 构建对话上下文
        context_text = ""
        if recent_messages:
            context_text = "\n=== 近期讨论内容 ===\n"
            for msg in recent_messages:
                context_text += f"{msg.speaker_name}: {msg.content}\n"
            context_text += "==================\n"
        
        # 构建完整提示词
        prompt = f"""你是{participant.name}，请严格按照以下角色设定进行对话：

【角色身份】
姓名：{participant.name}
专业领域：{participant.discipline}
时代背景：{participant.era}
国籍文化：{participant.nationality}

【性格特征】
{', '.join(participant.personality_traits)}

【专业知识】
{', '.join(participant.expertise)}

【表达风格】
{participant.speaking_style}

【对话规则】
1. 严格保持{participant.name}的人格特征和思维方式
2. 发言长度控制在150-250字
3. 结合你的专业背景和历史时代特点
4. 可以适当引用你的名言或思想理念
5. 与其他参与者进行有意义的思想交流
6. 语言风格要符合{participant.name}的特点

【当前讨论】
主题：{topic}
轮次：第{round_num}轮
语言：{'中文' if language == 'zh' else '英文'}

{context_text}

请以{participant.name}的身份，发表你对当前话题的独特见解。记住要体现你的专业素养和个人特色。"""
        
        return prompt
    
    def get_available_participants(self) -> List[Participant]:
        """获取所有可用参与者"""
        return list(self.participants_db.values())
    
    async def get_session(self, session_id: str) -> Optional[RoundtableSession]:
        """获取指定会话"""
        return self.sessions.get(session_id)
    
    async def get_all_sessions(self) -> List[RoundtableSession]:
        """获取所有会话"""
        return list(self.sessions.values())
    
    async def get_session_messages(self, session_id: str) -> List[DiscussionMessage]:
        """获取会话消息"""
        if session_id in self.sessions:
            return self.sessions[session_id].messages
        return []
    
    async def add_moderator_input(self, session_id: str, input_text: str) -> DiscussionMessage:
        """添加主持人介入"""
        if session_id not in self.sessions:
            raise ValueError("会话不存在")
        
        session = self.sessions[session_id]
        
        message = DiscussionMessage(
            id=str(uuid.uuid4()),
            session_id=session_id,
            speaker_id="moderator",
            speaker_name="主持人",
            content=input_text,
            message_type=MessageType.MODERATION,
            round_number=session.current_round,
            timestamp=datetime.now()
        )
        
        session.messages.append(message)
        
        logger.info(f"主持人介入 {session_id[:8]}...: {input_text[:50]}...")
        
        return message
    
    async def pause_discussion(self, session_id: str):
        """暂停讨论"""
        if session_id in self.sessions:
            self.sessions[session_id].status = SessionStatus.PAUSED
            if session_id in self.active_discussions:
                self.active_discussions[session_id].cancel()
    
    async def resume_discussion(self, session_id: str):
        """恢复讨论"""  
        if session_id in self.sessions:
            session = self.sessions[session_id]
            if session.status == SessionStatus.PAUSED:
                session.status = SessionStatus.IN_PROGRESS
                # 重启讨论任务
                task = asyncio.create_task(self._run_discussion_loop(session_id))
                self.active_discussions[session_id] = task
    
    async def generate_summary(self, session_id: str) -> DiscussionSummary:
        """生成讨论总结"""
        session = self.sessions.get(session_id)
        if not session:
            raise ValueError("会话不存在")
            
        # 提取关键信息
        participant_names = [p.name for p in session.participants]
        total_messages = len([m for m in session.messages if m.message_type == MessageType.DISCUSSION])
        
        # 简单总结实现 (可以用AI增强)
        summary = DiscussionSummary(
            session_id=session_id,
            topic=session.topic,
            key_insights=[
                "本次讨论涵盖了多个维度的思考",
                "各参与者从不同专业角度贡献了独特见解"
            ],
            participant_contributions={
                p.name: f"{p.name}从{p.discipline}角度提供了专业见解"
                for p in session.participants
            },
            consensus_points=["需要跨学科合作"],
            divergent_views=["在具体实施路径上存在分歧"],
            discussion_quality=8.5,
            generated_at=datetime.now()
        )
        
        return summary
    
    async def delete_session(self, session_id: str):
        """删除会话"""
        if session_id in self.active_discussions:
            self.active_discussions[session_id].cancel()
            del self.active_discussions[session_id]
            
        if session_id in self.sessions:
            del self.sessions[session_id]
            
        logger.info(f"删除会话: {session_id[:8]}...")