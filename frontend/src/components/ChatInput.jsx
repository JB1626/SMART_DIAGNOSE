import { useState } from "react";

const ChatInput = ({ onSend }) => {
  const [input, setInput] = useState("");

  const handleSend = (e) => {
    e.preventDefault();
    if (!input.trim()) return;
    onSend(input);
    setInput("");
  };

  return (
    <form onSubmit={handleSend} className="flex gap-3 border-t bg-slate-50 p-3">

      <input
        type="text"
        value={input}
        onChange={(e) => setInput(e.target.value)}
        className="flex-1 px-4 py-2 bg-white border rounded-xl text-sm 
                   focus:outline-none focus:ring-2 focus:ring-blue-500"
        placeholder="Describe your symptoms clearly..."
      />

      <button 
        type="submit" 
        className="px-5 py-2 bg-blue-600 hover:bg-blue-700 
                   text-white rounded-xl text-sm font-medium transition"
      >
        Send
      </button>

    </form>
  );
};

export default ChatInput;
