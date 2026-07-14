// 0. Node v18 साठी मोंगोडीबी कंपॅटिबिलिटी फिक्स (ही ओळ सर्वात वर असणे आवश्यक आहे)
if (!global.crypto) { global.crypto = require('crypto'); }

// Load Environment Variables
require('dotenv').config();

const express = require('express');
const mongoose = require('mongoose');
const helmet = require('helmet');
const rateLimit = require('express-rate-limit');

const authRoutes = require('./routes/auth');
const taskRoutes = require('./routes/tasks');

const app = express();

// 1. Security Middleware
app.use(helmet());
app.use(express.json());

// 2. API Rate Limiting
const limiter = rateLimit({
    windowMs: 15 * 60 * 1000, // 15 minutes
    max: 100,
    message: 'Too many requests from this IP, please try again later.'
});
app.use('/api/', limiter);

// 3. Mount Application Routes
app.use('/api/auth', authRoutes);
app.use('/api/tasks', taskRoutes);

// 4. Database Connection
const MONGO_URI = process.env.MONGO_URI || 'mongodb://127.0.0.1:27017/ai_task_platform';
mongoose.connect(MONGO_URI)
    .then(() => console.log('MongoDB connected successfully!'))
    .catch((err) => console.error('Database connection error:', err));

// 5. Root Route
app.get('/', (req, res) => {
    res.send('AI Task Platform API is running smoothly.');
});

// 6. Start Express Server
const PORT = 5000;
app.listen(PORT, () => {
    console.log(`Server is running on port ${PORT}...`);
});