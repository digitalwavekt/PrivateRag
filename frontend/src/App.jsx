import React, { useState } from 'react';
import axios from 'axios';

function App() {
  const [url, setUrl] = useState('');
  const [file, setFile] = useState(null);
  const [query, setQuery] = useState('');
  const [chatHistory, setChatHistory] = useState([]);
  const [status, setStatus] = useState('');

  const handleSyncUrl = async () => {
    setStatus('Syncing live data...');
    try {
      const res = await axios.post('http://localhost:5000/api/sync-live-data', { url });
      setStatus(res.data.message);
    } catch (err) {
      setStatus('Failed to sync URL');
    }
  };

  const handleFileUpload = async () => {
    if (!file) return;
    setStatus('Uploading and parsing file...');
    const formData = new FormData();
    formData.append('file', file);

    try {
      const res = await axios.post('http://localhost:5000/api/upload-doc', formData);
      setStatus(res.data.message);
    } catch (err) {
      setStatus('File upload failed');
    }
  };

  const handleAskAI = async () => {
    if (!query) return;
    setChatHistory(prev => [...prev, { role: 'user', text: query }]);
    const currentQuery = query;
    setQuery('');

    try {
      const res = await axios.post('http://localhost:5000/api/chat', { 
        question: currentQuery,
        liveUrlToCheck: url // Passing current URL to let backend check live status
      });

      setChatHistory(prev => [...prev, { role: 'ai', text: res.data.answer }]);
    } catch (err) {
      setChatHistory(prev => [...prev, { role: 'ai', text: 'Error fetching response.' }]);
    }
  };

  return (
    <div style={{ padding: '20px', fontFamily: 'Arial, sans-serif', maxWidth: '800px', margin: '0 auto' }}>
      <h2>⚡ Custom Live-Data RAG System</h2>
      <p style={{ color: 'gray' }}>Status: {status || "Idle"}</p>
      
      <hr />

      {/* Data Ingestion Section */}
      <div style={{ display: 'flex', gap: '20px', marginBottom: '20px' }}>
        <div style={{ flex: 1, border: '1px solid #ccc', padding: '15px', borderRadius: '8px' }}>
          <h3>Option 1: Sync Live Website/DB URL</h3>
          <input 
            type="text" 
            placeholder="https://example.com/data" 
            value={url} 
            onChange={(e) => setUrl(e.target.value)}
            style={{ width: '80%', padding: '8px', marginBottom: '10px' }}
          />
          <button onClick={handleSyncUrl} style={{ padding: '8px 12px', marginLeft: '5px' }}>Sync Now</button>
        </div>

        <div style={{ flex: 1, border: '1px solid #ccc', padding: '15px', borderRadius: '8px' }}>
          <h3>Option 2: Upload Files (PDF/TXT)</h3>
          <input type="file" onChange={(e) => setFile(e.target.files[0])} style={{ marginBottom: '10px' }} />
          <button onClick={handleFileUpload} style={{ display: 'block', padding: '8px 12px' }}>Upload</button>
        </div>
      </div>

      {/* Chat Section */}
      <div style={{ border: '1px solid #ccc', borderRadius: '8px', padding: '15px', minHeight: '300px' }}>
        <h3>Chat Interface</h3>
        <div style={{ height: '200px', overflowY: 'auto', border: '1px solid #eee', padding: '10px', marginBottom: '10px' }}>
          {chatHistory.map((msg, index) => (
            <div key={index} style={{ textAlign: msg.role === 'user' ? 'right' : 'left', margin: '5px 0' }}>
              <span style={{ backgroundColor: msg.role === 'user' ? '#dcf8c6' : '#f1f0f0', padding: '6px 12px', borderRadius: '15px', display: 'inline-block' }}>
                <strong>{msg.role === 'user' ? 'You: ' : 'AI: '}</strong>{msg.text}
              </span>
            </div>
          ))}
        </div>
        <div style={{ display: 'flex' }}>
          <input 
            type="text" 
            value={query} 
            onChange={(e) => setQuery(e.target.value)} 
            placeholder="Ask anything based on the live data..." 
            style={{ flex: 1, padding: '10px' }}
            onKeyDown={(e) => e.key === 'Enter' && handleAskAI()}
          />
          <button onClick={handleAskAI} style={{ padding: '10px 20px' }}>Send</button>
        </div>
      </div>
    </div>
  );
}

export default App;