import mongoose from "mongoose"

const connectDB = async () => {
  console.log('[DB DEBUG] Attempting to connect to MongoDB...');
  try {
    await mongoose.connect("mongodb://127.0.0.1:27017/ncert_db", {
      serverSelectionTimeoutMS: 5000
    });
    console.log('[DB DEBUG] MongoDB connected successfully');
  } catch (error) {
    console.error('[DB DEBUG] MongoDB connection error:', error.message);
  }
};

connectDB();