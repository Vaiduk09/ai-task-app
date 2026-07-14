const express = require('express');
const router = express.Router();
const Task = require('../models/Task');
const { protect } = require('../middleware/authMiddleware');
const redis = require('redis');

// Initialize Redis Client
const REDIS_URL = process.env.REDIS_URL || 'redis://127.0.0.1:6379';
const redisClient = redis.createClient({ url: REDIS_URL });
redisClient.connect().catch(console.error);

// Create and Enqueue Task
router.post('/create', protect, async (req, res) => {
    const { title, inputText, operation } = req.body;
    try {
        const newTask = new Task({
            title,
            inputText,
            operation,
            userId: req.user.id
        });
        const savedTask = await newTask.save();

        // Push task data to Redis queue for Python Worker
        const queuePayload = {
            taskId: savedTask._id.toString(),
            inputText: savedTask.inputText,
            operation: savedTask.operation
        };
        await redisClient.rPush('task_queue', JSON.stringify(queuePayload));

        res.status(202).json({ message: 'Task created and queued successfully', task: savedTask });
    } catch (err) {
        res.status(500).json({ error: err.message });
    }
});

// Get User Tasks History
router.get('/my-tasks', protect, async (req, res) => {
    try {
        const tasks = await Task.find({ userId: req.user.id }).sort({ createdAt: -1 });
        res.json(tasks);
    } catch (err) {
        res.status(500).json({ error: err.message });
    }
});

module.exports = router;               