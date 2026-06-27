const ChatMessage = ({ text, type }) => {
  const isUser = type === "user";
  const isMedicalReply = text.includes("Possible Condition:");

  // Professional diagnosis card UI
  if (!isUser && isMedicalReply) {
    const lines = text.split("\n").filter(l => l.trim() !== "");

    return (
      <div className="flex justify-start">
        <div className="bg-white border border-slate-200 rounded-2xl p-5 max-w-[80%] shadow-sm">

          <h3 className="text-slate-900 font-semibold text-base mb-4">
            Diagnosis Summary
          </h3>

          <div className="space-y-4 text-sm text-slate-800">

            <div>
              <p className="font-medium text-slate-900">Possible Condition</p>
              <p>{lines[1]}</p>
            </div>

            <div>
              <p className="font-medium text-slate-900">Severity</p>
              <p>{lines[3]}</p>
            </div>

            <div>
              <p className="font-medium text-slate-900">Suggested Guidance</p>
              <p>{lines[5]}</p>
            </div>

            <div>
              <p className="font-medium text-slate-900">Confidence</p>
              <p>{lines[7]}</p>
            </div>

            <div className="text-xs bg-amber-50 border border-amber-200 text-amber-700 px-3 py-2 rounded-lg">
              This tool does not replace professional medical advice.
            </div>

          </div>
        </div>
      </div>
    );
  }

  // Normal message bubbles
  return (
    <div className={`flex ${isUser ? "justify-end" : "justify-start"}`}>
      <div
        className={`
          px-4 py-3 rounded-2xl max-w-[75%] text-sm leading-relaxed
          ${isUser 
            ? "bg-blue-600 text-white"
            : "bg-white border border-slate-200 text-slate-800 shadow-sm"
          }
        `}
      >
        {text}
      </div>
    </div>
  );
};

export default ChatMessage;
