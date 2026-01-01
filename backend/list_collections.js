import mongoose from "mongoose";

const MONGO_URI = "mongodb://127.0.0.1:27017/ncert_db";

const listCols = async () => {
    try {
        await mongoose.connect(MONGO_URI, { serverSelectionTimeoutMS: 5000 });
        const collections = await mongoose.connection.db.listCollections().toArray();
        console.log("Collections in ncert_db:");
        collections.forEach(c => console.log(`- ${c.name}`));
    } catch (e) {
        console.error("Error:", e.message);
    } finally {
        await mongoose.disconnect();
    }
};

listCols();
