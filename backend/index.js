import express from 'express';
import cors from 'cors';
import dotenv from 'dotenv';
import { OpenAIEmbeddings, ChatOpenAI } from "@langchain/openai";
import { RecursiveCharacterTextSplitter } from "langchain/text_splitter";
import { MemoryVectorStore } from "langchain/vectorstores/memory";
import axios from 'axios';
import * as cheerio from 'cheerio';

dotenv.config();

const app = express();
app.use(cors());
app.use(express.json());

// Helper 1: Query ke basis par Google se Live Website URLs nikalna
async function getLiveUrlsFromQuery(query) {
    try {
        // Dhan API jaise issues ke liye hum automated search query banayenge
        const searchQuery = encodeURIComponent(query + " documentation official");
        const searchUrl = `https://html.duckduckgo.com/html/?q=${searchQuery}`;
        
        const { data } = await axios.get(searchUrl, {
            headers: { 'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36' }
        });
        
        const $ = cheerio.load(data);
        const urls = [];
        
        // Pehle top 2-3 links nikalte hain search result se
        $('.result__url').each((i, el) => {
            if (i < 3) {
                const link = $(el).text().trim();
                if (link) urls.push('https://' + link);
            }
        });
        
        return urls.length > 0 ? urls : ["https://dhan.co/"]; // Fallback URL
    } catch (error) {
        console.error("Search failed, using fallback:", error.message);
        return ["https://dhan.co/"]; 
    }
}

// Helper 2: Kisi bhi Live Website se Text Scrape karna
async function scrapeWebsiteContent(url) {
    try {
        console.log(`Scraping live data from: ${url}`);
        const { data } = await axios.get(url, { timeout: 5000 });
        const $ = cheerio.load(data);
        
        // Faltu cheezein jaise script aur style tag hatao
        $('script, style, nav, footer').remove();
        
        // Main content text nikalna
        const text = $('body').text().replace(/\s\s+/g, ' ').trim(); 
        return text;
    } catch (error) {
        console.error(`Could not scrape ${url}:`, error.message);
        return "";
    }
}

// Main Chat & Live RAG Route
app.post('/api/live-chat', async (req, res) => {
    const { question } = req.body;
    if (!question) return res.status(400).json({ error: "Question is required" });

    try {
        // STEP 1: Live websites dhoondho user ki query ke mutabik
        const liveUrls = await getLiveUrlsFromQuery(question);
        
        // STEP 2: Un websites se live data fetch karo
        let combinedLiveText = "";
        for (const url of liveUrls) {
            const siteText = await scrapeWebsiteContent(url);
            combinedLiveText += siteText + "\n\n";
        }

        if (!combinedLiveText || combinedLiveText.length < 100) {
            return res.status(500).json({ error: "Could not fetch enough live data for this query." });
        }

        // STEP 3: Live text ko chunks me todo (Text Splitter)
        const splitter = new RecursiveCharacterTextSplitter({
            chunkSize: 800,
            chunkOverlap: 150,
        });
        const docs = await splitter.createDocuments([combinedLiveText]);

        // STEP 4: Instantly naya Vector DB (In-Memory) banao is specific query ke liye
        console.log("Creating temporary Vector DB for this live data...");
        const embeddings = new OpenAIEmbeddings({ openAIApiKey: process.env.OPENAI_API_KEY });
        const tempVectorStore = await MemoryVectorStore.fromDocuments(docs, embeddings);

        // STEP 5: Similarity Search karke related chunks nikalo
        const relevantDocs = await tempVectorStore.similaritySearch(question, 4);
        const context = relevantDocs.map(d => d.pageContent).join("\n\n");

        // STEP 6: LLM ko context aur question bhejo final answer ke liye
        const model = new ChatOpenAI({ 
            modelName: "gpt-4o-mini", // Fast aur accurate short tasks ke liye
            openAIApiKey: process.env.OPENAI_API_KEY,
            temperature: 0.2
        });

        const systemPrompt = `You are a live-data AI assistant. You must answer the user's question using ONLY the fresh context scraped from the internet below.
        If the context doesn't contain the answer, use your pre-trained knowledge but mention that it is based on general knowledge, not live data.
        
        Live Scraped Context:
        ${context}
        
        User Question: ${question}`;

        const response = await model.invoke(systemPrompt);

        // Response send karo frontend ko
        res.json({ 
            answer: response.content,
            sources: liveUrls
        });

    } catch (err) {
        console.error(err);
        res.status(500).json({ error: err.message });
    }
});

const PORT = process.env.PORT || 5000;
app.listen(PORT, () => console.log(`Live RAG Engine running on port ${PORT}`));