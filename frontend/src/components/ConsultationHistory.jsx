import { useEffect, useState } from "react";
import { Link } from "react-router-dom";

const ConsultationHistory = () => {

  const [history, setHistory] = useState([]);

  useEffect(() => {
    const saved = JSON.parse(localStorage.getItem("consultations")) || [];
    setHistory(saved);
  }, []);

  return (
    <div className="max-w-4xl mx-auto p-6">

      <div className="mb-4">
        <Link to="/" className="text-blue-600 hover:underline">
          ← Back to Assistant
        </Link>
      </div>

      <h2 className="text-xl font-semibold text-slate-900 mb-4">
        Consultation History
      </h2>

      {history.length === 0 && (
        <p className="text-slate-600">
          No consultations recorded yet.
        </p>
      )}

      <div className="space-y-4">

        {history.map(item => (
          <div 
            key={item.id}
            className="bg-white border border-slate-200 rounded-xl p-4 shadow-sm"
          >
            <p className="text-xs text-slate-500 mb-2">
              {new Date(item.date).toLocaleString()}
            </p>

            <p><b>Symptoms:</b> {item.symptoms}</p>
            <p><b>Condition:</b> {item.condition}</p>
            <p><b>Severity:</b> {item.severity}</p>
            <p><b>Confidence:</b> {item.confidence}</p>
            <p><b>Guidance:</b> {item.guidance}</p>
          </div>
        ))}

      </div>

      <button
        onClick={() => {
          localStorage.removeItem("consultations");
          setHistory([]);
        }}
        className="mt-6 px-4 py-2 bg-red-600 text-white rounded-lg"
      >
        Clear History
      </button>

    </div>
  );
};

export default ConsultationHistory;
