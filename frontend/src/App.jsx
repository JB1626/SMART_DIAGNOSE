import { BrowserRouter, Routes, Route } from "react-router-dom";
import AppLayout from "./components/AppLayout";
import ChatWindow from "./components/ChatWindow";
import ConsultationHistory from "./components/ConsultationHistory";
import HealthArticles from "./components/HealthArticles";
import Settings from "./components/Settings";

function App() {
  return (
    <BrowserRouter>
      <Routes>

        <Route path="/" element={<AppLayout />}>
          <Route index element={<ChatWindow />} />
          <Route path="history" element={<ConsultationHistory />} />
          <Route path="articles" element={<HealthArticles />} />
          <Route path="settings" element={<Settings />} />
        </Route>

      </Routes>
    </BrowserRouter>
  );
}

export default App;
