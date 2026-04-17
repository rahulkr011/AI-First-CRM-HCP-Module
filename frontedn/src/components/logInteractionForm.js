import React from "react";

export default function LogInteractionForm() {
  return (
    <div style={{ width: "60%" }}>
      <h2>Log HCP Interaction</h2>

      <input placeholder="HCP Name" />
      <select>
        <option>Meeting</option>
        <option>Call</option>
      </select>

      <textarea placeholder="Notes..." />

      <button>Save</button>
    </div>
  );
}