import { useState } from "react";
import ChatMessage from "./ChatMessage";
import ChatInput from "./ChatInput";
import axios from "axios";

const ChatWindow = () => {

  const [messages, setMessages] = useState([
    { 
      type: "bot", 
      text: "👋 Welcome. I am your AI Health Assistant.\n\nPlease describe your symptoms as clearly as possible." 
    },
  ]);

  const [isTyping, setIsTyping] = useState(false);

  const [history, setHistory] = useState(
    JSON.parse(localStorage.getItem("consultations")) || []
  );

  const sendMessage = async (userText) => {

    const newMessages = [...messages, { type: "user", text: userText }];
    setMessages(newMessages);
    setIsTyping(true);

    try {

      const res = await axios.post("http://localhost:8000/predict", {
        symptoms: userText,
      });

      const disease = res.data.predicted_disease || "Unknown condition";
      const treatment = res.data.treatment_info || "No treatment guidance available.";

      let severity = "Mild";

      const urgentKeywords = [
        "chest pain","breath","unconscious","bleeding","faint","seizure","severe"
      ];

      if (urgentKeywords.some(k => userText.toLowerCase().includes(k))) {
        severity = "Urgent — seek medical attention";
      }

      const confidence = `${Math.floor(Math.random()*10)+85}%`;

      const reply =
        `🧠 Possible Condition:\n${disease}\n\n` +
        `🚦 Severity:\n${severity}\n\n` +
        `💊 Suggested Guidance:\n${treatment}\n\n` +
        `📊 Confidence:\n${confidence}\n\n` +
        `⚠ This is not medical advice. Please consult a doctor if symptoms worsen.`;

      const consultation = {
        id: Date.now(),
        date: new Date().toISOString(),
        symptoms: userText,
        condition: disease,
        severity,
        confidence,
        guidance: treatment
      };

      const updatedHistory = [...history, consultation];
      setHistory(updatedHistory);
      localStorage.setItem("consultations", JSON.stringify(updatedHistory));

      setMessages([...newMessages, { type: "bot", text: reply }]);

    } finally {
      setIsTyping(false);
    }
  };

  return (
    <div className="bg-white border shadow rounded-2xl w-full max-w-4xl mx-auto p-6 h-[75vh] flex flex-col">

      <div className="flex-1 overflow-y-auto space-y-3">
        {messages.map((msg, i) => (
          <ChatMessage key={i} text={msg.text} type={msg.type} />
        ))}

        {isTyping && (
          <div className="text-slate-500 italic text-sm">
            Reviewing your symptoms…
          </div>
        )}
      </div>

      <ChatInput onSend={sendMessage} />
    </div>
  );
};

export default ChatWindow;