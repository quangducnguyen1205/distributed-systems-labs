// Initialize Socket.IO connection
const socket = io();

// DOM elements
const usernameInput = document.getElementById('username-input');
const setUsernameBtn = document.getElementById('set-username-btn');
const currentUsername = document.getElementById('current-username');
const messageInput = document.getElementById('message-input');
const sendBtn = document.getElementById('send-btn');
const messages = document.getElementById('messages');
const typingIndicator = document.getElementById('typing-indicator');
const userCount = document.getElementById('user-count');

let myUsername = 'Anonymous';
let typingTimeout;

// Set username
setUsernameBtn.addEventListener('click', () => {
  const newUsername = usernameInput.value.trim();
  if (newUsername && newUsername.length > 0) {
    myUsername = newUsername;
    socket.emit('change_username', newUsername);
    currentUsername.textContent = myUsername;
    messageInput.disabled = false;
    sendBtn.disabled = false;
    usernameInput.value = '';
    addSystemMessage(`You are now known as ${myUsername}`);
  }
});

// Send message
function sendMessage() {
  const message = messageInput.value.trim();
  if (message && myUsername !== 'Anonymous') {
    socket.emit('new_message', { message });
    messageInput.value = '';
    socket.emit('typing', false);
  }
}

sendBtn.addEventListener('click', sendMessage);

messageInput.addEventListener('keypress', (e) => {
  if (e.key === 'Enter') {
    sendMessage();
  }
});

// Typing indicator
messageInput.addEventListener('input', () => {
  if (myUsername !== 'Anonymous') {
    socket.emit('typing', true);
    
    clearTimeout(typingTimeout);
    typingTimeout = setTimeout(() => {
      socket.emit('typing', false);
    }, 1000);
  }
});

// Socket event listeners
socket.on('user_connected', (data) => {
  userCount.textContent = `👥 Users online: ${data.totalUsers}`;
  if (data.userId !== socket.id) {
    addSystemMessage(`${data.username} joined the chat`);
  }
});

socket.on('user_disconnected', (data) => {
  userCount.textContent = `👥 Users online: ${data.totalUsers}`;
  addSystemMessage(`${data.username} left the chat`);
});

socket.on('username_changed', (data) => {
  if (data.userId !== socket.id) {
    addSystemMessage(`${data.oldUsername} changed name to ${data.newUsername}`);
  }
});

socket.on('new_message', (data) => {
  const isOwnMessage = data.userId === socket.id;
  addMessage(data.username, data.message, data.timestamp, isOwnMessage);
});

socket.on('typing', (data) => {
  typingIndicator.textContent = `${data.username} is typing...`;
  typingIndicator.style.display = 'block';
  
  setTimeout(() => {
    typingIndicator.style.display = 'none';
  }, 1500);
});

// Helper functions
function addMessage(username, message, timestamp, isOwn = false) {
  const messageDiv = document.createElement('div');
  messageDiv.className = `message ${isOwn ? 'own-message' : 'other-message'}`;
  
  messageDiv.innerHTML = `
    <div class="message-header">
      <span class="message-username">${username}</span>
      <span class="message-timestamp">${timestamp}</span>
    </div>
    <div class="message-content">${escapeHtml(message)}</div>
  `;
  
  messages.appendChild(messageDiv);
  messages.scrollTop = messages.scrollHeight;
}

function addSystemMessage(text) {
  const messageDiv = document.createElement('div');
  messageDiv.className = 'system-message';
  messageDiv.textContent = text;
  messages.appendChild(messageDiv);
  messages.scrollTop = messages.scrollHeight;
}

function escapeHtml(text) {
  const div = document.createElement('div');
  div.textContent = text;
  return div.innerHTML;
}

// Auto-focus on username input
usernameInput.focus();
