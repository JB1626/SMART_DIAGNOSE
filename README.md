# 🩺 SMART DIAGNOSE

An interactive AI-powered health assistant that allows users to **describe symptoms in natural language** and receive:

✅ A predicted possible health condition  
✅ Treatment guidance sourced from trusted **NHS UK** resources  

This project demonstrates a complete **ML-powered full-stack application**, built with:

🟦 React + Vite (Frontend)  
🟨 FastAPI (Backend)  
🧠 Scikit-Learn (ML Model)

> ⚠️ **Disclaimer:** This chatbot is for **educational & demonstration purposes only** and should **not** be used as medical advice.

---

## 🚀 Features

✔ Conversational chat-style UI  
✔ Accepts natural-language symptom descriptions  
✔ ML model predicts likely disease  
✔ Real-time treatment lookup from NHS UK  
✔ Fast & lightweight REST API  
✔ CORS-enabled frontend ↔ backend communication  
✔ Clean, modular & readable codebase  

---

## 🏗 Tech Stack

### 🟦 Frontend
- React + Vite  
- Tailwind CSS  
- Axios  

### 🟨 Backend
- FastAPI  
- Uvicorn  
- Scikit-Learn  
- Pandas  
- Joblib  
- Requests + BeautifulSoup *(NHS scraping)*  

---

## 📂 Folder Structure

SMART_DIAGNOSE/  
│  
├── backend/  
│   ├── app.py  
│   ├── predict.py  
│   ├── fetch_treatment.py  
│   ├── train_model.py  
│   ├── data/  
│   │   └── Symptom2Disease.csv  
│   └── models/  
│       └── disease_predictor.pkl  
│  
└── frontend/  
    ├── src/  
    │   ├── ChatWindow.jsx  
    │   ├── ChatMessage.jsx  
    │   └── ChatInput.jsx  
    └── package.json  


---

## ⚙️ Setup Instructions

### 🔹 Clone the repository
```bash
git clone <https://github.com/JB1626/SMART_DIAGNOSE.git>
cd SMART_DIAGNOSE

🟨 Backend Setup (FastAPI)
cd backend

Install dependencies
pip install fastapi uvicorn pandas scikit-learn joblib requests beautifulsoup4
This creates:
backend/models/disease_predictor.pkl

Start the backend
uvicorn app:app --reload

API runs at:
http://127.0.0.1:8000
Docs available at:
http://127.0.0.1:8000/docs

🟦 Frontend Setup (React + Vite)
cd ../frontend
npm install
npm run dev

Frontend runs at:
http://localhost:5173
```

## 💬 How It Works
1️⃣ User types symptoms (e.g., “fever, cough and headache”)  
2️⃣ React sends a POST request → /predict  
3️⃣ FastAPI backend:  
preprocesses text  
runs ML model  
predicts disease  
scrapes NHS for treatment guidance  
4️⃣ Response is returned  
5️⃣ Bot replies in chat format 🎯  

---

## 🧠 Machine Learning Model
Logistic Regression classifier  
TF-IDF text vectorization  
Trained on symptom → disease mappings  
Saved using joblib for reuse  

---

## ⚠️ Disclaimer
This project is intended for learning & demonstration only.  
It does not provide certified medical advice.  
Always consult a qualified doctor for real-world medical concerns.  

---

## ✨ Future Enhancements
🔹 Improve NLP symptom extraction  
🔹 Add confidence scoring  
🔹 UI enhancements & animations  
🔹 Save conversation history  
🔹 Cloud deployment  
🔹 Mobile-friendly layout  

---

## 🙌 Acknowledgements
🏥 Treatment info — NHS UK  
⚙ Frameworks — FastAPI & React  
📚 Machine Learning — Scikit-Learn  
