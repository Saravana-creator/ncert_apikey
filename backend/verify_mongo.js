import mongoose from "mongoose";

// Use the same connection string as in db.js
const MONGO_URI = "mongodb://127.0.0.1:27017/ncert_db";

const checkDB = async () => {
    try {
        await mongoose.connect(MONGO_URI);
        console.log("Connected to MongoDB...");

        // Get the Chat model (minimal definition for checking)
        const ChatSchema = new mongoose.Schema({ userId: String, messages: Array });
        const Chat = mongoose.model("Chat", ChatSchema);

        const count = await Chat.countDocuments();
        console.log(`Total Chat Documents: ${count}`);

        if (count > 0) {
            const latestChats = await Chat.find().sort({ _id: -1 }).limit(5);
            console.log("\nLast 5 User IDs with chat data:");
            latestChats.forEach(chat => {
                console.log(`- UserID: ${chat.userId} | Messages: ${chat.messages.length}`);
            });

            // Look at the very latest one's content
            const latest = latestChats[0];
            if (latest && latest.messages.length > 0) {
                console.log("\nLatest Message Preview:");
                const lastMsg = latest.messages[latest.messages.length - 1];
                console.log(`[${lastMsg.role}] ${lastMsg.content.substring(0, 100)}...`);
            }
        } else {
            console.log("No data found in 'chats' collection.");
        }

        await mongoose.disconnect();
        console.log("\nDisconnected from MongoDB.");
    } catch (error) {
        console.error("Error checking MongoDB:", error);
    }
};

checkDB();
