import React, { useState, useEffect } from 'react';
import {
  Box,
  Paper,
  TextField,
  Button,
  List,
  ListItem,
  ListItemText,
  Typography,
  Grid,
  IconButton,
} from '@mui/material';
import SendIcon from '@mui/icons-material/Send';
import { chatService } from '../services/api';

const Chat = () => {
  const [messages, setMessages] = useState([]);
  const [newMessage, setNewMessage] = useState('');
  const [rooms, setRooms] = useState([]);
  const [currentRoom, setCurrentRoom] = useState(null);

  useEffect(() => {
    loadRooms();
  }, []);

  useEffect(() => {
    if (currentRoom) {
      loadMessages(currentRoom.id);
    }
  }, [currentRoom]);

  const loadRooms = async () => {
    try {
      const roomsData = await chatService.getRooms();
      setRooms(roomsData);
      if (roomsData.length > 0 && !currentRoom) {
        setCurrentRoom(roomsData[0]);
      }
    } catch (error) {
      console.error('Failed to load rooms:', error);
    }
  };

  const loadMessages = async (roomId) => {
    try {
      const messagesData = await chatService.getMessages(roomId);
      setMessages(messagesData);
    } catch (error) {
      console.error('Failed to load messages:', error);
    }
  };

  const handleSendMessage = async () => {
    if (!newMessage.trim() || !currentRoom) return;

    try {
      const message = await chatService.sendMessage(currentRoom.id, {
        content: newMessage,
        sender_id: 'current-user', // Replace with actual user ID
      });
      setMessages([...messages, message]);
      setNewMessage('');
    } catch (error) {
      console.error('Failed to send message:', error);
    }
  };

  const handleKeyPress = (event) => {
    if (event.key === 'Enter' && !event.shiftKey) {
      event.preventDefault();
      handleSendMessage();
    }
  };

  return (
    <Grid container spacing={2} sx={{ height: '80vh' }}>
      {/* Room List */}
      <Grid item xs={3}>
        <Paper sx={{ height: '100%', p: 2 }}>
          <Typography variant="h6" gutterBottom>
            Chat Rooms
          </Typography>
          <List>
            {rooms.map((room) => (
              <ListItem
                key={room.id}
                button
                selected={currentRoom?.id === room.id}
                onClick={() => setCurrentRoom(room)}
              >
                <ListItemText primary={room.name} />
              </ListItem>
            ))}
          </List>
        </Paper>
      </Grid>

      {/* Chat Area */}
      <Grid item xs={9}>
        <Paper sx={{ height: '100%', display: 'flex', flexDirection: 'column' }}>
          {/* Chat Header */}
          <Box sx={{ p: 2, borderBottom: '1px solid #eee' }}>
            <Typography variant="h6">
              {currentRoom?.name || 'Select a room'}
            </Typography>
          </Box>

          {/* Messages */}
          <Box sx={{ flexGrow: 1, overflow: 'auto', p: 2 }}>
            {messages.map((message) => (
              <Box key={message.id} sx={{ mb: 2 }}>
                <Typography variant="caption" color="text.secondary">
                  {message.sender_id} - {message.timestamp}
                </Typography>
                <Typography variant="body1">{message.content}</Typography>
              </Box>
            ))}
          </Box>

          {/* Message Input */}
          <Box sx={{ p: 2, borderTop: '1px solid #eee' }}>
            <Box sx={{ display: 'flex', gap: 1 }}>
              <TextField
                fullWidth
                multiline
                maxRows={3}
                value={newMessage}
                onChange={(e) => setNewMessage(e.target.value)}
                onKeyPress={handleKeyPress}
                placeholder="Type a message..."
                variant="outlined"
                size="small"
              />
              <IconButton
                color="primary"
                onClick={handleSendMessage}
                disabled={!newMessage.trim()}
              >
                <SendIcon />
              </IconButton>
            </Box>
          </Box>
        </Paper>
      </Grid>
    </Grid>
  );
};

export default Chat;