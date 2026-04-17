import React from "react";
import ChatBox from "./components/ChatBox";
import LogInteractionForm from "./components/LogInteractionForm";

function App() {
  return (
    <div style={{ display: "flex" }}>
      <LogInteractionForm />
      <ChatBox />
    </div>
  );
}

export default App;