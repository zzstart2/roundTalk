import React from 'react';
import { Typography, Box, Button, Container } from '@mui/material';
import { Link } from 'react-router-dom';

const Home = () => {
  return (
    <Container maxWidth="md">
      <Box
        sx={{
          display: 'flex',
          flexDirection: 'column',
          alignItems: 'center',
          textAlign: 'center',
          py: 8,
        }}
      >
        <Typography variant="h2" component="h1" gutterBottom>
          Welcome to RoundTalk
        </Typography>
        <Typography variant="h5" color="text.secondary" paragraph>
          A modern, real-time chat application built with React and FastAPI
        </Typography>
        <Box sx={{ mt: 4 }}>
          <Button
            variant="contained"
            size="large"
            component={Link}
            to="/chat"
            sx={{ mr: 2 }}
          >
            Start Chatting
          </Button>
          <Button
            variant="outlined"
            size="large"
            component={Link}
            to="/login"
          >
            Login
          </Button>
        </Box>
      </Box>
    </Container>
  );
};

export default Home;