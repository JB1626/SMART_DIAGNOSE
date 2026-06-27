import { Outlet, NavLink } from "react-router-dom";

const AppLayout = () => {
  return (
    <div className="min-h-screen bg-[#F4F7FB] flex">

      {/* SIDEBAR */}
      <aside className="w-64 bg-white border-r shadow-sm">
        <div className="p-6 border-b">
          <h1 className="text-lg font-semibold text-slate-800 flex gap-2">
            🩺 AI Health Assistant
          </h1>
          <p className="text-xs text-slate-500 mt-1">
            Your AI-powered health companion
          </p>
        </div>

        <nav className="p-4 space-y-2">

          <NavLink 
            to="/"
            end
            className={({isActive}) =>
              `block px-3 py-2 rounded-lg text-sm
               ${isActive ? "bg-blue-50 text-blue-700" : "text-slate-700 hover:bg-slate-100"}`
            }
          >
            Dashboard
          </NavLink>

          <NavLink 
            to="/history"
            className={({isActive}) =>
              `block px-3 py-2 rounded-lg text-sm
               ${isActive ? "bg-blue-50 text-blue-700" : "text-slate-700 hover:bg-slate-100"}`
            }
          >
            Consultation History
          </NavLink>

          <NavLink 
            to="/articles"
            className={({isActive}) =>
              `block px-3 py-2 rounded-lg text-sm
               ${isActive ? "bg-blue-50 text-blue-700" : "text-slate-700 hover:bg-slate-100"}`
            }
          >
            Health Articles
          </NavLink>

          <NavLink 
            to="/settings"
            className={({isActive}) =>
              `block px-3 py-2 rounded-lg text-sm
               ${isActive ? "bg-blue-50 text-blue-700" : "text-slate-700 hover:bg-slate-100"}`
            }
          >
            Settings
          </NavLink>

        </nav>
      </aside>


      {/* MAIN CONTENT */}
      <main className="flex-1 p-8">
        <Outlet />
      </main>

    </div>
  );
};

export default AppLayout;
