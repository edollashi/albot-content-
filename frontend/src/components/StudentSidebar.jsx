import { Home, BookOpen, FileText, BarChart3, User, LogOut, ShoppingBag, Trophy } from "lucide-react";
import { useNavigate, useLocation } from "react-router-dom";
import { useState } from "react";

const StudentSidebar = ({ user, onLogout }) => {
  const navigate = useNavigate();
  const location = useLocation();
  const [isOpen, setIsOpen] = useState(true);

  // Get userId from localStorage if user prop is not available yet
  const userId = user?.id || localStorage.getItem('userId');
  
  console.log('StudentSidebar - user:', user);
  console.log('StudentSidebar - userId:', userId);

  const menuItems = [
    {
      icon: Home,
      label: "Dashboard",
      path: userId ? `/student/dashboard?studentId=${userId}` : "/",
      color: "bg-blue-500"
    },
    {
      icon: BookOpen,
      label: "Mësimet",
      path: "/lesson-select",
      color: "bg-purple-500"
    },
    {
      icon: FileText,
      label: "Kuizet",
      path: userId ? `/subject-quizzes?userId=${userId}` : "/subject-quizzes",
      color: "bg-green-500"
    },
    {
      icon: ShoppingBag,
      label: "Shop",
      path: "/shop",
      color: "bg-pink-500",
      badge: "🆕"
    },
    {
      icon: Trophy,
      label: "Renditja",
      path: "/leaderboard",
      color: "bg-yellow-500",
      badge: "🔥"
    },
    {
      icon: BarChart3,
      label: "Notat e Mia",
      path: userId ? `/student/dashboard?studentId=${userId}` : "/",
      color: "bg-orange-500"
    }
  ];

  return (
    <>
      {/* Mobile Toggle */}
      <button
        onClick={() => setIsOpen(!isOpen)}
        className="lg:hidden fixed top-4 left-4 z-50 bg-white p-2 rounded-lg shadow-lg"
      >
        <div className="w-6 h-0.5 bg-gray-600 mb-1"></div>
        <div className="w-6 h-0.5 bg-gray-600 mb-1"></div>
        <div className="w-6 h-0.5 bg-gray-600"></div>
      </button>

      {/* Sidebar */}
      <div
        className={`fixed left-0 top-0 h-full bg-gradient-to-b from-indigo-600 to-purple-700 text-white transition-all duration-300 z-40 ${
          isOpen ? "w-64" : "w-0 lg:w-20"
        } overflow-hidden`}
      >
        <div className="p-6">
          {/* Logo/Header */}
          <div className="mb-8 text-center">
            {isOpen ? (
              <>
                <div className="text-4xl mb-2">🎓</div>
                <h2 className="text-xl font-bold">ALBOT EDU</h2>
                <p className="text-sm text-indigo-200 mt-1">
                  {user?.first_name} {user?.last_name}
                </p>
              </>
            ) : (
              <div className="text-3xl">🎓</div>
            )}
          </div>

          {/* Menu Items */}
          <nav className="space-y-3">
            {menuItems.map((item, index) => {
              const Icon = item.icon;
              const isActive = location.pathname === item.path;

              return (
                <button
                  key={index}
                  onClick={() => {
                    console.log('Navigating to:', item.path);
                    navigate(item.path);
                  }}
                  className={`w-full flex items-center gap-4 p-4 rounded-xl transition-all ${
                    isActive
                      ? "bg-white text-indigo-600 shadow-lg scale-105"
                      : "hover:bg-white/10 text-white"
                  }`}
                >
                  <div
                    className={`${item.color} p-2 rounded-lg ${
                      isActive ? "bg-opacity-20" : "bg-white/20"
                    }`}
                  >
                    <Icon className="w-5 h-5" />
                  </div>
                  {isOpen && (
                    <div className="flex items-center gap-2 flex-1">
                      <span className="font-medium">{item.label}</span>
                      {item.badge && (
                        <span className="text-xs bg-red-500 text-white px-2 py-0.5 rounded-full">
                          {item.badge}
                        </span>
                      )}
                    </div>
                  )}
                </button>
              );
            })}
          </nav>

          {/* User Profile */}
          {isOpen && (
            <div className="mt-8 pt-8 border-t border-white/20">
              <button
                onClick={() => navigate("/student-dashboard")}
                className="w-full flex items-center gap-3 p-3 rounded-xl hover:bg-white/10 transition-all"
              >
                <div className="bg-white/20 p-2 rounded-full">
                  <User className="w-5 h-5" />
                </div>
                <div className="text-left">
                  <p className="font-medium text-sm">{user?.first_name}</p>
                  <p className="text-xs text-indigo-200">Student</p>
                </div>
              </button>
            </div>
          )}

          {/* Logout */}
          {isOpen && (
            <button
              onClick={onLogout}
              className="w-full mt-4 flex items-center gap-3 p-3 rounded-xl hover:bg-red-500/20 text-red-200 hover:text-white transition-all"
            >
              <LogOut className="w-5 h-5" />
              <span className="font-medium">Dil</span>
            </button>
          )}
        </div>

        {/* Toggle Button (Desktop) */}
        <button
          onClick={() => setIsOpen(!isOpen)}
          className="hidden lg:block absolute -right-3 top-8 bg-white text-indigo-600 rounded-full p-1.5 shadow-lg hover:scale-110 transition-transform"
        >
          {isOpen ? (
            <svg className="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24">
              <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M15 19l-7-7 7-7" />
            </svg>
          ) : (
            <svg className="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24">
              <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M9 5l7 7-7 7" />
            </svg>
          )}
        </button>
      </div>
    </>
  );
};

export default StudentSidebar;
