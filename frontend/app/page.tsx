"use client";

import { useState } from "react";

export default function Home() {
  const [message, setMessage] = useState("");
  //const [messages, setMessages] = useState([]);

  const [messages, setMessages] = useState<
  { role: string; content: string }[]
>([]);
  //const [file, setFile] = useState(null);
  
  const [file, setFile] = useState<File | null>(null);

  const [loading, setLoading] = useState(false);

  const sendMessage = async () => {
    if (!message.trim()) return;

    const userMessage = {
      role: "user",
      content: message,
    };

    setMessages((prev) => [...prev, userMessage]);
    setLoading(true);

    try {
      const response = await fetch("http://127.0.0.1:8000/chat", {
        method: "POST",
        headers: {
          "Content-Type": "application/json",
        },
        body: JSON.stringify({
          message: message,
        }),
      });

      const data = await response.json();

      const aiMessage = {
        role: "assistant",
        content: data.answer,
      };

      setMessages((prev) => [...prev, aiMessage]);
    } catch (err) {
      console.error(err);
    }

    setMessage("");
    setLoading(false);
  };

  const uploadPDF = async () => {
    if (!file) return;

    const formData = new FormData();
    formData.append("file", file);

    setLoading(true);

    try {
      await fetch("http://127.0.0.1:8000/upload", {
        method: "POST",
        body: formData,
      });

      alert("PDF uploaded and ingested!");
    } catch (err) {
      console.error(err);
    }

    setLoading(false);
  };

  return (
    <div className="flex h-screen bg-[#212121] text-white">
      
      {/* Sidebar */}
      <div className="w-72 bg-[#171717] p-4 flex flex-col border-r border-gray-800">
        <h1 className="text-2xl font-bold mb-6">DevOps RAG Bot</h1>

        <label className="cursor-pointer bg-[#2f2f2f] p-3 rounded-xl text-center hover:bg-[#3a3a3a]">
          + Upload PDF
          <input
            type="file"
            accept=".pdf"
            className="hidden"
            
            onChange={(e) => setFile(e.target.files?.[0] ?? null)}

          />
        </label>

        <button
          onClick={uploadPDF}
          className="mt-4 bg-white text-black p-3 rounded-xl font-semibold hover:bg-gray-200"
        >
          Upload & Ingest
        </button>
      </div>

      {/* Main Chat */}
      <div className="flex-1 flex flex-col">

        {/* Messages */}
        <div className="flex-1 overflow-y-auto p-6 space-y-6">
          {messages.map((msg, idx) => (
            <div
              key={idx}
              className={`max-w-3xl p-4 rounded-2xl ${
                msg.role === "user"
                  ? "bg-[#303030] ml-auto"
                  : "bg-[#444654]"
              }`}
            >
              {msg.content}
            </div>
          ))}

          {loading && (
            <div className="bg-[#444654] p-4 rounded-2xl max-w-xs">
              Thinking...
            </div>
          )}
        </div>

        {/* Input */}
        <div className="p-4 border-t border-gray-800 bg-[#171717]">
          <div className="flex gap-3">
            <input
              type="text"
              placeholder="Ask anything about your PDF..."
              className="flex-1 bg-[#2f2f2f] p-4 rounded-xl outline-none"
              value={message}
              onChange={(e) => setMessage(e.target.value)}
              onKeyDown={(e) => {
                if (e.key === "Enter") sendMessage();
              }}
            />

            <button
              onClick={sendMessage}
              className="bg-white text-black px-6 rounded-xl font-semibold hover:bg-gray-200"
            >
              Send
            </button>
          </div>
        </div>

      </div>
    </div>
  );
}