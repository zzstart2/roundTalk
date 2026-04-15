import asyncio
import uuid
import os
import logging
from datetime import datetime
from typing import Dict, List, Optional
from openai import AsyncOpenAI

logger = logging.getLogger(__name__)


class Participant:
    """AI参与者角色"""
    def __init__(self, id: str, name: str, discipline: str, era: str, 
                 personality: List[str], expertise: List[str], style: str):
        self.id = id
        self.name = name
        self.discipline = discipline
        self.era = era
        self.personality_traits = personality
        self.expertise = expertise
        self.speaking_style = style


class DiscussionMessage:
    """讨论消息"""
    def __init__(self, id: str, session_id: str, speaker_id: str, 
                 speaker_name: str, content: str, round_number: int):
        self.id = id
        self.session_id = session_id
        self.speaker_id = speaker_id
        self.speaker_name = speaker_name
        self.content = content
        self.round_number = round_number
        self.timestamp = datetime.now()


class RoundtableSession:
    """圆桌讨论会话"""
    def __init__(self, session_id: str, topic: str, participants: List[Participant], 
                 max_rounds: int = 3):
        self.session_id = session_id
        self.topic = topic
        self.participants = participants
        self.messages = []
        self.status = "created"
        self.current_round = 0
        self.max_rounds = max_rounds
        self.created_at = datetime.now()


class DiscussionEngine:
    """
    RoundTalk对话引擎
    
    负责管理AI角色对话：
    - 会话管理
    - AI角色人格模拟
    - 多轮对话编排
    """
    
    def __init__(self):
        # 初始化OpenAI客户端
        api_key = os.getenv("OPENAI_API_KEY")
        if not api_key:
            logger.warning("未找到OPENAI_API_KEY环境变量")
        
        self.client = AsyncOpenAI(api_key=api_key) if api_key else None
        
        # 会话存储
        self.sessions: Dict[str, RoundtableSession] = {}
        
        # 初始化AI角色
        self.participants_db = self._initialize_participants()
        
        logger.info("讨论引擎初始化完成")
    
    def _initialize_participants(self) -> Dict[str, Participant]:
        """初始化AI角色数据库"""
        participants = {
            "einstein": Participant(
                id="einstein",
                name="阿尔伯特·爱因斯坦",
                discipline="理论物理学",
                era="20世纪",
                personality=["好奇心强", "富有想象力", "谦逊", "幽默"],
                expertise=["相对论", "量子力学", "科学哲学"],
                style="善于用比喻解释复杂概念，经常提出反问"
            ),
            
            "confucius": Participant(
                id="confucius", 
                name="孔子",
                discipline="哲学与教育",
                era="春秋时期",
                personality=["仁慈", "智慧", "谦逊", "重视教育"],
                expertise=["儒家思想", "教育理论", "道德哲学"],
                style="言简意赅，善用比喻，常引经据典"
            ),
            
            "davinci": Participant(
                id="davinci",
                name="列奥纳多·达·芬奇", 
                discipline="艺术与科学",
                era="文艺复兴",
                personality=["多才多艺", "观察敏锐", "创新思维"],
                expertise=["绘画", "解剖学", "工程设计", "发明创造"],
                style="跨领域思考，善于发现事物间的联系"
            ),
            
            "curie": Participant(
                id="curie",
                name="玛丽·居里",
                discipline="化学与物理学", 
                era="19-20世纪",
                personality=["坚韧不拔", "专注", "严谨", "开拓精神"],
                expertise=["放射性", "化学元素", "科学研究方法"],
                style="严谨客观，注重实验证据，鼓励科学探索"
            )
        }
        
        logger.info(f"初始化了 {len(participants)} 个AI角色")
        return participants
    
    async def create_session(self, topic: str, participant_ids: List[str], 
                           rounds: int = 3) -> RoundtableSession:
        """创建新的讨论会话"""
        
        # 验证参数
        if len(participant_ids) < 2 or len(participant_ids) > 6:
            raise ValueError("参与者数量必须在2-6人之间")
            
        participants = []
        for pid in participant_ids:
            if pid not in self.participants_db:
                raise ValueError(f"未知的参与者ID: {pid}")
            participants.append(self.participants_db[pid])
        
        # 创建会话
        session_id = str(uuid.uuid4())
        session = RoundtableSession(
            session_id=session_id,
            topic=topic,
            participants=participants,
            max_rounds=rounds
        )
        
        self.sessions[session_id] = session
        logger.info(f"创建会话: {session_id[:8]}... 主题: {topic}")
        
        return session
    
    async def start_discussion(self, session_id: str):
        """启动讨论"""
        if session_id not in self.sessions:
            raise ValueError("会话不存在")
        
        session = self.sessions[session_id]
        session.status = "in_progress"
        
        # 添加开场白
        opening_msg = DiscussionMessage(
            id=str(uuid.uuid4()),
            session_id=session_id,
            speaker_id="moderator",
            speaker_name="主持人",
            content=f"欢迎各位参与今天的圆桌讨论！今天的主题是：{session.topic}",
            round_number=0
        )
        session.messages.append(opening_msg)
        
        # 启动讨论循环
        asyncio.create_task(self._run_discussion_loop(session_id))
        
        logger.info(f"启动讨论: {session_id[:8]}...")
    
    async def _run_discussion_loop(self, session_id: str):
        """运行讨论主循环"""
        session = self.sessions[session_id]
        
        try:
            for round_num in range(1, session.max_rounds + 1):
                session.current_round = round_num
                logger.info(f"会话 {session_id[:8]}... 第 {round_num} 轮")
                
                # 每个参与者发言
                for participant in session.participants:
                    message = await self._generate_participant_response(
                        session, participant, round_num
                    )
                    session.messages.append(message)
                    
                    # 模拟思考间隔
                    await asyncio.sleep(2)
            
            # 讨论完成
            session.status = "completed"
            logger.info(f"讨论完成: {session_id[:8]}...")
            
        except Exception as e:
            logger.error(f"讨论循环错误: {e}")
            session.status = "error"
    
    async def _generate_participant_response(self, session: RoundtableSession, 
                                           participant: Participant, round_num: int) -> DiscussionMessage:
        """生成参与者回应"""
        
        # 构建提示词
        prompt = self._build_prompt(participant, session.topic, session.messages, round_num)
        
        try:
            if self.client:
                # 调用OpenAI API
                response = await self.client.chat.completions.create(
                    model="gpt-4",
                    messages=[
                        {"role": "system", "content": prompt},
                        {"role": "user", "content": f"请以{participant.name}的身份发言"}
                    ],
                    max_tokens=300,
                    temperature=0.8
                )
                content = response.choices[0].message.content.strip()
            else:
                # 模拟回复
                content = f"[{participant.name}]: 作为{participant.discipline}领域的专家，我认为这是一个值得深入探讨的话题..."
                
        except Exception as e:
            logger.error(f"AI回应生成失败: {e}")
            content = f"[{participant.name}正在思考...]"
        
        message = DiscussionMessage(
            id=str(uuid.uuid4()),
            session_id=session.session_id,
            speaker_id=participant.id,
            speaker_name=participant.name,
            content=content,
            round_number=round_num
        )
        
        return message
    
    def _build_prompt(self, participant: Participant, topic: str, 
                     messages: List[DiscussionMessage], round_num: int) -> str:
        """构建AI提示词"""
        
        # 获取近期对话
        recent_messages = messages[-3:] if len(messages) > 3 else messages
        context = ""
        if recent_messages:
            context = "\n=== 近期讨论 ===\n"
            for msg in recent_messages:
                context += f"{msg.speaker_name}: {msg.content}\n"
        
        prompt = f"""你是{participant.name}，{participant.discipline}领域的专家。

【角色背景】
- 时代：{participant.era}
- 专业：{participant.discipline}
- 性格：{', '.join(participant.personality_traits)}
- 专长：{', '.join(participant.expertise)}
- 风格：{participant.speaking_style}

【讨论规则】
1. 保持{participant.name}的人格特征
2. 发言150-250字
3. 结合专业背景发表见解
4. 可适当引用相关理论或名言

【当前讨论】
主题：{topic}
轮次：第{round_num}轮

{context}

请以{participant.name}的身份参与讨论："""

        return prompt
    
    def get_available_participants(self) -> List[Participant]:
        """获取可用参与者"""
        return list(self.participants_db.values())
    
    async def get_session(self, session_id: str) -> Optional[RoundtableSession]:
        """获取会话"""
        return self.sessions.get(session_id)
    
    async def get_all_sessions(self) -> List[RoundtableSession]:
        """获取所有会话"""
        return list(self.sessions.values())
    
    async def get_session_messages(self, session_id: str) -> List[DiscussionMessage]:
        """获取会话消息"""
        if session_id in self.sessions:
            return self.sessions[session_id].messages
        return []