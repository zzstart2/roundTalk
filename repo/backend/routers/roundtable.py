from fastapi import APIRouter, HTTPException, BackgroundTasks
from typing import List, Optional
import logging
from models.schemas import (
    RoundtableSession,
    RoundtableSessionCreate,
    DiscussionMessage,
    Participant,
    StartDiscussionRequest,
    DiscussionSummary
)
from services.engine import DiscussionEngine

logger = logging.getLogger(__name__)
router = APIRouter()

# 全局对话引擎实例
discussion_engine = DiscussionEngine()


@router.post("/sessions", response_model=RoundtableSession)
async def create_session(session_data: RoundtableSessionCreate):
    """
    创建新的圆桌讨论会话
    
    Args:
        session_data: 包含讨论主题、参与者列表、轮数等信息
        
    Returns:
        创建的会话对象
        
    Example:
        ```json
        {
            "topic": "人工智能对人类社会的影响",
            "participants": ["einstein", "confucius", "davinci"],
            "rounds": 3,
            "language": "zh"
        }
        ```
    """
    try:
        session = await discussion_engine.create_session(
            topic=session_data.topic,
            participant_ids=session_data.participants,
            rounds=session_data.rounds,
            language=session_data.language
        )
        logger.info(f"创建会话成功: {session.session_id}")
        return session
    except ValueError as e:
        logger.error(f"创建会话参数错误: {e}")
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        logger.error(f"创建会话失败: {e}")
        raise HTTPException(status_code=500, detail=f"创建会话失败: {str(e)}")


@router.get("/sessions", response_model=List[RoundtableSession])
async def get_sessions():
    """获取所有讨论会话列表"""
    try:
        sessions = await discussion_engine.get_all_sessions()
        return sessions
    except Exception as e:
        logger.error(f"获取会话列表失败: {e}")
        raise HTTPException(status_code=500, detail="获取会话列表失败")


@router.get("/sessions/{session_id}", response_model=RoundtableSession)
async def get_session(session_id: str):
    """获取指定会话的详细信息"""
    try:
        session = await discussion_engine.get_session(session_id)
        if not session:
            raise HTTPException(status_code=404, detail="会话未找到")
        return session
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"获取会话失败 {session_id}: {e}")
        raise HTTPException(status_code=500, detail="获取会话失败")


@router.post("/sessions/{session_id}/start")
async def start_discussion(
    session_id: str, 
    request: StartDiscussionRequest,
    background_tasks: BackgroundTasks
):
    """
    启动圆桌讨论
    
    这将开始AI角色之间的多轮对话。讨论将在后台异步进行，
    客户端可以通过轮询消息端点来获取实时对话内容。
    """
    try:
        # 验证会话存在
        session = await discussion_engine.get_session(session_id)
        if not session:
            raise HTTPException(status_code=404, detail="会话未找到")
            
        if session.status == "in_progress":
            raise HTTPException(status_code=400, detail="讨论已在进行中")
            
        # 在后台启动讨论
        background_tasks.add_task(
            discussion_engine.start_discussion,
            session_id,
            request.custom_prompt
        )
        
        return {
            "message": "讨论已启动",
            "session_id": session_id,
            "status": "starting",
            "tip": "请通过消息端点查看实时对话"
        }
        
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"启动讨论失败 {session_id}: {e}")
        raise HTTPException(status_code=500, detail=f"启动讨论失败: {str(e)}")


@router.get("/sessions/{session_id}/messages", response_model=List[DiscussionMessage])
async def get_session_messages(session_id: str):
    """获取会话的所有讨论消息"""
    try:
        messages = await discussion_engine.get_session_messages(session_id)
        return messages
    except Exception as e:
        logger.error(f"获取消息失败 {session_id}: {e}")
        raise HTTPException(status_code=500, detail="获取消息失败")


@router.post("/sessions/{session_id}/moderate")
async def moderate_discussion(session_id: str, moderator_input: dict):
    """
    主持人介入讨论
    
    Args:
        moderator_input: {"message": "主持人的引导性问题或观点"}
    """
    try:
        message_text = moderator_input.get("message", "")
        if not message_text:
            raise HTTPException(status_code=400, detail="主持人消息不能为空")
            
        result = await discussion_engine.add_moderator_input(
            session_id=session_id,
            input_text=message_text
        )
        
        return {
            "message": "主持人介入成功",
            "moderator_message": result
        }
        
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"主持人介入失败 {session_id}: {e}")
        raise HTTPException(status_code=500, detail="主持人介入失败")


@router.get("/participants", response_model=List[Participant])
async def get_available_participants():
    """
    获取所有可用的AI角色参与者
    
    返回历史名人AI角色列表，包括:
    - 科学家: 爱因斯坦、居里夫人、达芬奇等
    - 哲学家: 苏格拉底、孔子、康德等  
    - 艺术家: 莫扎特、毕加索等
    - 政治家: 甘地、林肯、丘吉尔等
    """
    try:
        participants = discussion_engine.get_available_participants()
        return participants
    except Exception as e:
        logger.error(f"获取参与者列表失败: {e}")
        raise HTTPException(status_code=500, detail="获取参与者列表失败")


@router.get("/sessions/{session_id}/summary", response_model=DiscussionSummary)
async def get_discussion_summary(session_id: str):
    """
    获取讨论总结
    
    为已完成的讨论生成智能总结，包括:
    - 关键观点提取
    - 各参与者贡献总结
    - 共识和分歧点分析
    """
    try:
        session = await discussion_engine.get_session(session_id)
        if not session:
            raise HTTPException(status_code=404, detail="会话未找到")
            
        if session.status != "completed":
            raise HTTPException(status_code=400, detail="讨论尚未完成，无法生成总结")
            
        summary = await discussion_engine.generate_summary(session_id)
        return summary
        
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"生成总结失败 {session_id}: {e}")
        raise HTTPException(status_code=500, detail="生成总结失败")


@router.post("/sessions/{session_id}/pause")
async def pause_discussion(session_id: str):
    """暂停正在进行的讨论"""
    try:
        result = await discussion_engine.pause_discussion(session_id)
        return {"message": "讨论已暂停", "session_id": session_id}
    except Exception as e:
        logger.error(f"暂停讨论失败 {session_id}: {e}")
        raise HTTPException(status_code=500, detail="暂停讨论失败")


@router.post("/sessions/{session_id}/resume")  
async def resume_discussion(session_id: str):
    """恢复已暂停的讨论"""
    try:
        result = await discussion_engine.resume_discussion(session_id)
        return {"message": "讨论已恢复", "session_id": session_id}
    except Exception as e:
        logger.error(f"恢复讨论失败 {session_id}: {e}")
        raise HTTPException(status_code=500, detail="恢复讨论失败")


@router.delete("/sessions/{session_id}")
async def delete_session(session_id: str):
    """删除指定会话"""
    try:
        await discussion_engine.delete_session(session_id)
        return {"message": "会话已删除", "session_id": session_id}
    except Exception as e:
        logger.error(f"删除会话失败 {session_id}: {e}")
        raise HTTPException(status_code=500, detail="删除会话失败")