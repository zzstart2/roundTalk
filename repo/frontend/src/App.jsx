import React, { useState, useEffect } from 'react'
import {
  Container,
  CssBaseline,
  ThemeProvider,
  createTheme,
  AppBar,
  Toolbar,
  Typography,
  Button,
  Box,
  Card,
  CardContent,
  Grid,
  Paper,
  Avatar,
  Chip,
  TextField,
  MenuItem,
  Dialog,
  DialogTitle,
  DialogContent,
  DialogActions,
  List,
  ListItem,
  ListItemText,
  ListItemAvatar,
  IconButton,
  CircularProgress,
  Alert
} from '@mui/material'
import {
  Forum,
  Add,
  PlayArrow,
  Refresh,
  PersonAdd
} from '@mui/icons-material'
import axios from 'axios'

// 创建主题
const theme = createTheme({
  palette: {
    primary: {
      main: '#2c5aa0',
    },
    secondary: {
      main: '#ff6b35',
    },
    background: {
      default: '#f5f7fa',
    },
  },
  typography: {
    h4: {
      fontWeight: 600,
    },
    h6: {
      fontWeight: 500,
    },
  },
})

// API配置
const api = axios.create({
  baseURL: import.meta.env.VITE_API_URL || 'http://localhost:8000',
})

function App() {
  // 状态管理
  const [sessions, setSessions] = useState([])
  const [participants, setParticipants] = useState([])
  const [currentSession, setCurrentSession] = useState(null)
  const [messages, setMessages] = useState([])
  const [loading, setLoading] = useState(false)
  const [createDialogOpen, setCreateDialogOpen] = useState(false)
  const [error, setError] = useState('')
  
  // 创建会话表单状态
  const [newSession, setNewSession] = useState({
    topic: '',
    participants: [],
    rounds: 3,
    language: 'zh'
  })

  // 初始化加载数据
  useEffect(() => {
    loadParticipants()
    loadSessions()
  }, [])

  // 自动刷新消息
  useEffect(() => {
    let interval
    if (currentSession) {
      interval = setInterval(() => {
        pollMessages(currentSession)
      }, 3000)
    }
    return () => {
      if (interval) clearInterval(interval)
    }
  }, [currentSession])

  // 加载可用参与者
  const loadParticipants = async () => {
    try {
      const response = await api.get('/api/v1/roundtable/participants')
      setParticipants(response.data)
    } catch (error) {
      console.error('加载参与者失败:', error)
      setError('加载参与者失败，请检查网络连接')
    }
  }

  // 加载会话列表
  const loadSessions = async () => {
    try {
      const response = await api.get('/api/v1/roundtable/sessions')
      setSessions(response.data)
    } catch (error) {
      console.error('加载会话失败:', error)
    }
  }

  // 创建新会话
  const createSession = async () => {
    if (!newSession.topic || newSession.participants.length < 2) {
      setError('请填写讨论主题并选择至少2个参与者')
      return
    }

    setLoading(true)
    setError('')
    try {
      const response = await api.post('/api/v1/roundtable/sessions', newSession)
      setSessions([...sessions, response.data])
      setCreateDialogOpen(false)
      setNewSession({ topic: '', participants: [], rounds: 3, language: 'zh' })
      setError('')
    } catch (error) {
      console.error('创建会话失败:', error)
      setError('创建会话失败，请重试')
    } finally {
      setLoading(false)
    }
  }

  // 开始讨论
  const startDiscussion = async (sessionId) => {
    setLoading(true)
    setError('')
    try {
      await api.post(`/api/v1/roundtable/sessions/${sessionId}/start`, {
        custom_prompt: null
      })
      setCurrentSession(sessionId)
      // 开始轮询消息
      pollMessages(sessionId)
    } catch (error) {
      console.error('启动讨论失败:', error)
      setError('启动讨论失败，请重试')
    } finally {
      setLoading(false)
    }
  }

  // 轮询消息
  const pollMessages = async (sessionId) => {
    try {
      const response = await api.get(`/api/v1/roundtable/sessions/${sessionId}/messages`)
      setMessages(response.data)
    } catch (error) {
      console.error('获取消息失败:', error)
    }
  }

  // 渲染参与者选择
  const renderParticipantSelection = () => (
    <Box sx={{ mt: 2 }}>
      <Typography variant="subtitle1" gutterBottom>
        选择参与者 (2-6人)
      </Typography>
      <Grid container spacing={1}>
        {participants.map((participant) => (
          <Grid item key={participant.id}>
            <Chip
              avatar={<Avatar>{participant.avatar_emoji}</Avatar>}
              label={participant.name}
              clickable
              color={newSession.participants.includes(participant.id) ? 'primary' : 'default'}
              onClick={() => {
                const selected = newSession.participants.includes(participant.id)
                const newParticipants = selected
                  ? newSession.participants.filter(id => id !== participant.id)
                  : [...newSession.participants, participant.id]
                
                if (newParticipants.length <= 6) {
                  setNewSession({ ...newSession, participants: newParticipants })
                }
              }}
              sx={{ m: 0.5 }}
            />
          </Grid>
        ))}
      </Grid>
    </Box>
  )

  // 渲染消息列表
  const renderMessages = () => (
    <Paper sx={{ maxHeight: 500, overflow: 'auto', p: 2 }}>
      {messages.length === 0 ? (
        <Typography variant="body2" color="text.secondary" textAlign="center" sx={{ py: 4 }}>
          暂无讨论消息，点击开始按钮启动讨论
        </Typography>
      ) : (
        <List>
          {messages.map((message, index) => (
            <ListItem key={message.id || index} alignItems="flex-start">
              <ListItemAvatar>
                <Avatar>
                  {participants.find(p => p.id === message.speaker_id)?.avatar_emoji || 
                   (message.speaker_id === 'moderator' ? '🎯' : '🤖')}
                </Avatar>
              </ListItemAvatar>
              <ListItemText
                primary={
                  <Box sx={{ display: 'flex', alignItems: 'center', gap: 1 }}>
                    <Typography variant="subtitle2">
                      {message.speaker_name}
                    </Typography>
                    <Chip
                      label={`第${message.round_number}轮`}
                      size="small"
                      variant="outlined"
                    />
                  </Box>
                }
                secondary={
                  <Typography variant="body2" sx={{ mt: 1 }}>
                    {message.content}
                  </Typography>
                }
              />
            </ListItem>
          ))}
        </List>
      )}
    </Paper>
  )

  const currentSessionData = sessions.find(s => s.session_id === currentSession)

  return (
    <ThemeProvider theme={theme}>
      <CssBaseline />
      
      {/* 顶部导航栏 */}
      <AppBar position="static">
        <Toolbar>
          <Forum sx={{ mr: 2 }} />
          <Typography variant="h6" component="div" sx={{ flexGrow: 1 }}>
            RoundTalk - 圆桌会议AI模拟器
          </Typography>
          <Button
            color="inherit"
            startIcon={<Add />}
            onClick={() => setCreateDialogOpen(true)}
          >
            新建讨论
          </Button>
        </Toolbar>
      </AppBar>

      <Container maxWidth="lg" sx={{ mt: 4, mb: 4 }}>
        {error && (
          <Alert severity="error" sx={{ mb: 2 }} onClose={() => setError('')}>
            {error}
          </Alert>
        )}

        {/* 主要内容区域 */}
        <Grid container spacing={4}>
          {/* 左侧会话列表 */}
          <Grid item xs={12} md={4}>
            <Card>
              <CardContent>
                <Box sx={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', mb: 2 }}>
                  <Typography variant="h6">讨论会话</Typography>
                  <IconButton onClick={loadSessions} size="small">
                    <Refresh />
                  </IconButton>
                </Box>
                
                {sessions.length === 0 ? (
                  <Box sx={{ textAlign: 'center', py: 4 }}>
                    <Typography variant="body2" color="text.secondary" gutterBottom>
                      暂无会话
                    </Typography>
                    <Button
                      variant="outlined"
                      startIcon={<Add />}
                      onClick={() => setCreateDialogOpen(true)}
                      size="small"
                    >
                      创建第一个讨论
                    </Button>
                  </Box>
                ) : (
                  <List>
                    {sessions.map((session) => (
                      <ListItem
                        key={session.session_id}
                        button
                        selected={currentSession === session.session_id}
                        onClick={() => {
                          setCurrentSession(session.session_id)
                          pollMessages(session.session_id)
                        }}
                      >
                        <ListItemText
                          primary={session.topic}
                          secondary={
                            <Box>
                              <Typography variant="caption">
                                {session.participants.length}人参与 · {session.status}
                              </Typography>
                              <br />
                              <Box sx={{ display: 'flex', gap: 0.5, mt: 0.5, flexWrap: 'wrap' }}>
                                {session.participants.slice(0, 3).map((p) => (
                                  <Chip
                                    key={p.id}
                                    label={p.name}
                                    size="small"
                                    variant="outlined"
                                  />
                                ))}
                                {session.participants.length > 3 && (
                                  <Chip 
                                    label={`+${session.participants.length - 3}`} 
                                    size="small" 
                                    variant="outlined"
                                  />
                                )}
                              </Box>
                            </Box>
                          }
                        />
                        {session.status === 'created' && (
                          <IconButton
                            color="primary"
                            onClick={(e) => {
                              e.stopPropagation()
                              startDiscussion(session.session_id)
                            }}
                            disabled={loading}
                          >
                            {loading ? <CircularProgress size={20} /> : <PlayArrow />}
                          </IconButton>
                        )}
                      </ListItem>
                    ))}
                  </List>
                )}
              </CardContent>
            </Card>
          </Grid>

          {/* 右侧讨论区域 */}
          <Grid item xs={12} md={8}>
            <Card>
              <CardContent>
                <Box sx={{ display: 'flex', justifyContent: 'between', alignItems: 'center', mb: 2 }}>
                  <Typography variant="h6">
                    {currentSessionData ? currentSessionData.topic : '讨论内容'}
                  </Typography>
                  {currentSessionData && (
                    <Chip 
                      label={currentSessionData.status} 
                      color={currentSessionData.status === 'in_progress' ? 'success' : 'default'}
                    />
                  )}
                </Box>
                
                {currentSession ? renderMessages() : (
                  <Paper sx={{ p: 4, textAlign: 'center' }}>
                    <Forum sx={{ fontSize: 60, color: 'text.secondary', mb: 2 }} />
                    <Typography variant="h6" gutterBottom>
                      选择一个会话开始观看讨论
                    </Typography>
                    <Typography variant="body2" color="text.secondary">
                      或创建新的圆桌讨论会话
                    </Typography>
                  </Paper>
                )}
              </CardContent>
            </Card>
          </Grid>
        </Grid>

        {/* 创建会话对话框 */}
        <Dialog
          open={createDialogOpen}
          onClose={() => setCreateDialogOpen(false)}
          maxWidth="md"
          fullWidth
        >
          <DialogTitle>创建新的圆桌讨论</DialogTitle>
          <DialogContent>
            <TextField
              autoFocus
              margin="dense"
              label="讨论主题"
              fullWidth
              variant="outlined"
              value={newSession.topic}
              onChange={(e) => setNewSession({ ...newSession, topic: e.target.value })}
              placeholder="例如: 人工智能对人类社会的影响"
              sx={{ mb: 2 }}
            />
            
            <Grid container spacing={2}>
              <Grid item xs={6}>
                <TextField
                  select
                  label="讨论轮数"
                  value={newSession.rounds}
                  onChange={(e) => setNewSession({ ...newSession, rounds: parseInt(e.target.value) })}
                  fullWidth
                >
                  {[1, 2, 3, 4, 5].map((rounds) => (
                    <MenuItem key={rounds} value={rounds}>
                      {rounds}轮
                    </MenuItem>
                  ))}
                </TextField>
              </Grid>
              <Grid item xs={6}>
                <TextField
                  select
                  label="讨论语言"
                  value={newSession.language}
                  onChange={(e) => setNewSession({ ...newSession, language: e.target.value })}
                  fullWidth
                >
                  <MenuItem value="zh">中文</MenuItem>
                  <MenuItem value="en">English</MenuItem>
                </TextField>
              </Grid>
            </Grid>

            {renderParticipantSelection()}
          </DialogContent>
          <DialogActions>
            <Button onClick={() => setCreateDialogOpen(false)}>
              取消
            </Button>
            <Button
              onClick={createSession}
              variant="contained"
              disabled={loading || !newSession.topic || newSession.participants.length < 2}
            >
              {loading ? '创建中...' : '创建讨论'}
            </Button>
          </DialogActions>
        </Dialog>
      </Container>
    </ThemeProvider>
  )
}

export default App