import mongoose from "mongoose";

const MONGO_URI = "mongodb://127.0.0.1:27017/ncert_db";

const testWrite = async () => {
    console.log("=== MongoDB Write Test ===");
    try {
        console.log(`Attempting to connect to: ${MONGO_URI}`);
        await mongoose.connect(MONGO_URI);
        console.log("✓ Connected to MongoDB successfully.");

        const TestSchema = new mongoose.Schema({
            userId: String,
            messages: [{ role: String, content: String, time: { type: Date, default: Date.now } }]
        }, { collection: 'chats' }); // Explicitly targeting the 'chats' collection

        const ChatModel = mongoose.model("TestChat", TestSchema);

        const testUser = "test_user_" + Date.now();
        console.log(`Attempting to write test document for user: ${testUser}`);

        const result = await ChatModel.findOneAndUpdate(
            { userId: testUser },
            { $push: { messages: { role: "user", content: "test message" } } },
            { upsert: true, new: true }
        );

        if (result && result.userId === testUser) {
            console.log("✓ Test write successful!");
            console.log("Resulting Document ID:", result._id);
        } else {
            console.error("✗ Write failed or returned unexpected result.");
        }

    } catch (error) {
        console.error("✗ Error during MongoDB write test:");
        console.error(error);
    } finally {
        await mongoose.disconnect();
        console.log("Disconnected from MongoDB.");
    }
};

testWrite();
