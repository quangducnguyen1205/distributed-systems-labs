const express = require('express');
const app = express();
const http = require('http').createServer(app);
const io = require('socket.io')(http);
const path = require('path');

// Set view engine
app.set('view engine', 'ejs');
app.set('views', path.join(__dirname, 'views'));

// Serve static files
app.use(express.static(path.join(__dirname, 'public')));

// Store connected users
let users = {};

// Routes
app.get('/', (req, res) => {
  res.render('index');
});

// Socket.IO connection handling
io.on('connection', (socket) => {
  console.log('New user connected:', socket.id);
  
  // Assign default username
  users[socket.id] = `User${Object.keys(users).length + 1}`;
  
  // Notify all clients about the new user
  io.emit('user_connected', {
    userId: socket.id,
    username: users[socket.id],
    totalUsers: Object.keys(users).length
  });

  // Handle username change
  socket.on('change_username', (newUsername) => {
    const oldUsername = users[socket.id];
    users[socket.id] = newUsername;
    console.log(`User ${oldUsername} changed name to ${newUsername}`);
    
    io.emit('username_changed', {
      userId: socket.id,
      oldUsername: oldUsername,
      newUsername: newUsername
    });
  });

  // Handle new message
  socket.on('new_message', (data) => {
    const username = users[socket.id];
    console.log(`Message from ${username}: ${data.message}`);
    
    io.emit('new_message', {
      userId: socket.id,
      username: username,
      message: data.message,
      timestamp: new Date().toLocaleTimeString()
    });
  });

  // Handle typing indicator
  socket.on('typing', (isTyping) => {
    socket.broadcast.emit('typing', {
      userId: socket.id,
      username: users[socket.id],
      isTyping: isTyping
    });
  });

  // Handle disconnect
  socket.on('disconnect', () => {
    console.log('User disconnected:', socket.id);
    const username = users[socket.id];
    delete users[socket.id];
    
    io.emit('user_disconnected', {
      userId: socket.id,
      username: username,
      totalUsers: Object.keys(users).length
    });
  });
});

const PORT = process.env.PORT || 3000;
http.listen(PORT, () => {
  console.log(`Server running on http://localhost:${PORT}`);
});
