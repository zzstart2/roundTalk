from pydantic import BaseModel, Field
from typing import List, Optional, Dict
from datetime import datetime
from enum import Enum


class MessageType(str, Enum):
    """消息类型枚举"""
    OPENING = "opening"          # 开场白
    DISCUSSION = "discussion"    # 讨论发言
    QUESTION = "question"        # 提问
    RESPONSE = "response"        # 回应
    MODERATION = "moderation"    # 主持人介入
    SUMMARY = "summary"          # 总结


class SessionStatus(str, Enum):
    """会话状态枚举"""
    CREATED = "created"          # 已创建
    IN_PROGRESS = "in_progress"  # 进行中
    PAUSED = "paused"           # 暂停
    COMPLETED = "completed"      # 已完成
    ERROR = "error"             # 错误


class Participant(BaseModel):
    """AI参与者角色模型"""
    id: str = Field(..., description="角色唯一标识")
    name: str = Field(..., description="角色姓名")
    discipline: str = Field(..., description="主要专业领域")
    era: str = Field(..., description="历史时代")
    nationality: str = Field(..., description="国籍/文化背景")
    personality_traits: List[str] = Field(default_factory=list, description="性格特征列表")
    expertise: List[str] = Field(default_factory=list, description="专业知识领域")
    speaking_style: str = Field(..., description="说话风格和表达特点")
    avatar_emoji: str = Field("🤖", description="头像表情符号")
    biography: Optional[str] = Field(None, description="简短生平介绍")
    
    class Config:
        json_schema_extra = {
            "example": {
                "id": "einstein",
                "name": "阿尔伯特·爱因斯坦",
                "discipline": "理论物理学",
                "era": "20世纪",
                "nationality": "德裔美国人",
                "personality_traits": ["好奇心强", "富有想象力", "谦逊", "幽默感"],
                "expertise": ["相对论", "量子力学", "科学哲学"],
                "speaking_style": "善于用生动比喻解释复杂概念，经常提出反问启发思考",
                "avatar_emoji": "🧠",
                "biography": "20世纪最伟大的理论物理学家，提出狭义和广义相对论"
            }
        }


class DiscussionMessage(BaseModel):
    """讨论消息模型"""
    id: str = Field(..., description="消息唯一标识")
    session_id: str = Field(..., description="所属会话ID")
    speaker_id: str = Field(..., description="发言者ID")
    speaker_name: str = Field(..., description="发言者姓名")
    content: str = Field(..., description="消息内容")
    message_type: MessageType = Field(..., description="消息类型")
    round_number: int = Field(..., description="讨论轮次")
    timestamp: datetime = Field(default_factory=datetime.now, description="发言时间")
    references: List[str] = Field(default_factory=list, description="引用的消息ID列表")
    
    class Config:
        json_schema_extra = {
            "example": {
                "id": "msg_001",
                "session_id": "session_123",
                "speaker_id": "einstein",
                "speaker_name": "阿尔伯特·爱因斯坦",
                "content": "关于这个问题，我认为想象力比知识更重要。知识是有限的，而想象力则拥抱整个世界...",
                "message_type": "discussion",
                "round_number": 1,
                "timestamp": "2024-01-15T10:30:00",
                "references": []
            }
        }


class RoundtableSession(BaseModel):
    """圆桌讨论会话模型"""
    session_id: str = Field(..., description="会话唯一标识")
    topic: str = Field(..., description="讨论主题")
    participants: List[Participant] = Field(..., description="参与者列表")
    messages: List[DiscussionMessage] = Field(default_factory=list, description="讨论消息列表")
    status: SessionStatus = Field(default=SessionStatus.CREATED, description="会话状态")
    current_round: int = Field(default=0, description="当前讨论轮次")
    max_rounds: int = Field(default=3, description="最大讨论轮次")
    language: str = Field(default="zh", description="讨论语言(zh/en)")
    created_at: datetime = Field(default_factory=datetime.now, description="创建时间")
    started_at: Optional[datetime] = Field(None, description="开始讨论时间")
    completed_at: Optional[datetime] = Field(None, description="完成时间")
    settings: Dict = Field(default_factory=dict, description="额外设置")
    
    class Config:
        json_schema_extra = {
            "example": {
                "session_id": "session_123",
                "topic": "人工智能对人类社会的影响",
                "participants": [
                    {"id": "einstein", "name": "阿尔伯特·爱因斯坦", "discipline": "理论物理学"},
                    {"id": "confucius", "name": "孔子", "discipline": "哲学与教育"}
                ],
                "status": "created",
                "current_round": 0,
                "max_rounds": 3,
                "language": "zh",
                "created_at": "2024-01-15T10:00:00"
            }
        }


class RoundtableSessionCreate(BaseModel):
    """创建圆桌会话请求模型"""
    topic: str = Field(..., min_length=5, max_length=200, description="讨论主题")
    participants: List[str] = Field(
        ..., 
        min_items=2, 
        max_items=6, 
        description="参与者ID列表(2-6人)"
    )
    rounds: int = Field(default=3, ge=1, le=10, description="讨论轮数(1-10)")
    language: str = Field(default="zh", description="讨论语言(zh/en)")
    custom_settings: Optional[Dict] = Field(default_factory=dict, description="自定义设置")
    
    class Config:
        json_schema_extra = {
            "example": {
                "topic": "科技创新与人文精神的平衡",
                "participants": ["einstein", "confucius", "davinci"],
                "rounds": 4,
                "language": "zh",
                "custom_settings": {"allow_moderation": True}
            }
        }


class StartDiscussionRequest(BaseModel):
    """开始讨论请求模型"""
    custom_prompt: Optional[str] = Field(
        None, 
        max_length=500,
        description="自定义开场提示(可选)"
    )
    
    class Config:
        json_schema_extra = {
            "example": {
                "custom_prompt": "请各位从各自的专业角度深入探讨这个问题的多个层面"
            }
        }


class DiscussionSummary(BaseModel):
    """讨论总结模型"""
    session_id: str = Field(..., description="会话ID")
    topic: str = Field(..., description="讨论主题")
    key_insights: List[str] = Field(default_factory=list, description="关键观点列表")
    participant_contributions: Dict[str, str] = Field(
        default_factory=dict, 
        description="各参与者主要贡献"
    )
    consensus_points: List[str] = Field(default_factory=list, description="共识要点")
    divergent_views: List[str] = Field(default_factory=list, description="分歧观点")
    discussion_quality: float = Field(
        default=0.0, 
        ge=0.0, 
        le=10.0, 
        description="讨论质量评分(0-10)"
    )
    generated_at: datetime = Field(default_factory=datetime.now, description="总结生成时间")
    
    class Config:
        json_schema_extra = {
            "example": {
                "session_id": "session_123",
                "topic": "人工智能的伦理思考",
                "key_insights": [
                    "AI发展需要在效率和人性之间找到平衡",
                    "技术进步应当服务于提升人类整体福祉",
                    "跨学科合作是解决AI伦理问题的关键"
                ],
                "participant_contributions": {
                    "爱因斯坦": "从科学理性角度分析了AI的发展潜力和局限性",
                    "孔子": "强调了AI发展中道德教化和人文关怀的重要性"
                },
                "consensus_points": [
                    "AI需要适当的伦理约束和监管",
                    "技术应当增强而非取代人类的核心价值"
                ],
                "divergent_views": [
                    "对于AI是否会威胁人类自主性存在不同看法",
                    "在AI监管的严格程度上观点有分歧"
                ],
                "discussion_quality": 8.5
            }
        }


class APIResponse(BaseModel):
    """API通用响应模型"""
    success: bool = Field(True, description="操作是否成功")
    message: str = Field("", description="响应消息")
    data: Optional[Dict] = Field(None, description="响应数据")
    error: Optional[str] = Field(None, description="错误信息")
    timestamp: datetime = Field(default_factory=datetime.now, description="响应时间")


class ParticipantFilter(BaseModel):
    """参与者筛选条件"""
    discipline: Optional[str] = Field(None, description="专业领域筛选")
    era: Optional[str] = Field(None, description="历史时代筛选")
    nationality: Optional[str] = Field(None, description="国籍筛选")
    

class SessionFilter(BaseModel):
    """会话筛选条件"""
    status: Optional[SessionStatus] = Field(None, description="会话状态筛选")
    language: Optional[str] = Field(None, description="讨论语言筛选")
    created_after: Optional[datetime] = Field(None, description="创建时间起始")
    created_before: Optional[datetime] = Field(None, description="创建时间截止")
    min_participants: Optional[int] = Field(None, ge=2, description="最少参与者数")
    max_participants: Optional[int] = Field(None, le=6, description="最多参与者数")


class DiscussionStats(BaseModel):
    """讨论统计信息"""
    total_sessions: int = Field(default=0, description="总会话数")
    active_sessions: int = Field(default=0, description="活跃会话数") 
    completed_sessions: int = Field(default=0, description="已完成会话数")
    total_messages: int = Field(default=0, description="总消息数")
    popular_topics: List[str] = Field(default_factory=list, description="热门话题")
    active_participants: List[str] = Field(default_factory=list, description="活跃参与者")
    average_session_duration: float = Field(default=0.0, description="平均会话时长(分钟)")


class ModeratorInput(BaseModel):
    """主持人输入模型"""
    message: str = Field(..., min_length=1, max_length=500, description="主持人消息内容")
    redirect_focus: Optional[str] = Field(None, description="引导讨论方向")
    
    class Config:
        json_schema_extra = {
            "example": {
                "message": "让我们从实际应用的角度来探讨这个问题",
                "redirect_focus": "practical_applications"
            }
        }