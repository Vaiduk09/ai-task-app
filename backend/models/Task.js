const mongoose = require('mongoose');

const TaskSchema = new mongoose.Schema({
    title: { type: String, required: true },
    inputText: { type: String, required: true },
    operation: { type: String, required: true, enum: ['Uppercase', 'Lowercase', 'Reverse String', 'Word Count'] },
    status: { type: String, default: 'Pending', enum: ['Pending', 'Running', 'Success', 'Failed'] },
    result: { type: String, default: '' },
    log: { type: String, default: '' },
    userId: { type: mongoose.Schema.Types.ObjectId, ref: 'User', required: true },
    createdAt: { type: Date, default: Date.now }
});

// Compound index for fast fetching by user and date
TaskSchema.index({ userId: 1, createdAt: -1 });

module.exports = mongoose.model('Task', TaskSchema);