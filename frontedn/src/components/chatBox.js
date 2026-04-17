import React, { useState } from "react";
import axios from "axios";

export default function ChatBox() {
  const [input, setInput] = useState("");
  const [response, setResponse] = useState("");

  const sendMessage = async () => {
    const res = await axios.post("http://localhost:8000/chat", null, {
      params: { input }
    });

    setResponse(JSON.stringify(res.data, null, 2));
  };

  return (
    <div style={{ width: "40%" }}>
      <h3>AI Assistant</h3>
      <textarea onChange={(e) => setInput(e.target.value)} />
      <button onClick={sendMessage}>Send</button>
      <pre>{response}</pre>
    </div>
  );
}