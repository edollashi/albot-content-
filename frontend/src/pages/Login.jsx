import { useState } from "react";
import { useNavigate } from "react-router-dom";
import { Card, CardContent } from "../components/ui/card";
import { Button } from "../components/ui/button";
import { toast } from "sonner";

const BACKEND_URL = process.env.REACT_APP_BACKEND_URL || "";

export default function Login() {
  const navigate = useNavigate();
  const [email, setEmail] = useState("");
  const [password, setPassword] = useState("");
  const [loading, setLoading] = useState(false);

  const handleLogin = async (e) => {
    e.preventDefault();
    setLoading(true);

    try {
      const response = await fetch(`${BACKEND_URL}/api/auth/login`, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ email, password })
      });

      if (response.ok) {
        const data = await response.json();
        
        // Save token and user to localStorage
        localStorage.setItem("token", data.access_token);
        localStorage.setItem("user", JSON.stringify(data.user));
        localStorage.setItem("userId", data.user.id); // Save userId for easy access
        
        toast.success(`Mirë se vini, ${data.user.first_name}!`);
        
        // Redirect based on role
        if (data.user.role === "teacher") {
          localStorage.setItem("teacherId", data.user.id); // Save teacherId specifically
          navigate(`/teacher/clean?teacherId=${data.user.id}`);
        } else if (data.user.role === "parent") {
          navigate(`/parent/dashboard?parentId=${data.user.id}`);
        } else if (data.user.role === "student") {
          navigate(`/student/dashboard?studentId=${data.user.id}`);
        } else {
          navigate("/");
        }
      } else {
        const error = await response.json();
        toast.error(error.detail || "Email ose password gabim");
      }
    } catch (error) {
      console.error("Login error:", error);
      toast.error("Gabim në lidhje me serverin");
    }
    
    setLoading(false);
  };

  return (
    <div className="min-h-screen bg-gradient-to-b from-blue-50 via-purple-50 to-pink-50 flex items-center justify-center px-4">
      <Card className="w-full max-w-md">
        <CardContent className="p-8">
          {/* Logo & Title */}
          <div className="text-center mb-8">
            <div className="text-6xl mb-4">📚</div>
            <h1 className="text-3xl font-bold text-gray-900 mb-2">
              ALBOT EDU
            </h1>
            <p className="text-gray-600">
              Platformë Edukative për Shqipëri
            </p>
          </div>

          {/* Login Form */}
          <form onSubmit={handleLogin} className="space-y-6">
            <div>
              <label className="block text-sm font-medium text-gray-700 mb-2">
                Email
              </label>
              <input
                type="email"
                value={email}
                onChange={(e) => setEmail(e.target.value)}
                placeholder="email@shembull.com"
                required
                className="w-full p-3 border-2 border-gray-300 rounded-lg focus:border-blue-500 focus:outline-none"
              />
            </div>

            <div>
              <label className="block text-sm font-medium text-gray-700 mb-2">
                Password
              </label>
              <input
                type="password"
                value={password}
                onChange={(e) => setPassword(e.target.value)}
                placeholder="••••••••"
                required
                className="w-full p-3 border-2 border-gray-300 rounded-lg focus:border-blue-500 focus:outline-none"
              />
            </div>

            <Button
              type="submit"
              disabled={loading}
              className="w-full bg-gradient-to-r from-blue-500 to-purple-500 hover:from-blue-600 hover:to-purple-600 text-white py-3 text-lg"
            >
              {loading ? "Duke u lidhur..." : "Hyr"}
            </Button>
          </form>

          {/* Quick Access Buttons */}
          <div className="mt-6 grid grid-cols-2 gap-3">
            <Button
              type="button"
              onClick={() => navigate('/teacher/login')}
              className="bg-indigo-500 hover:bg-indigo-600 text-white"
            >
              🏫 Për Mësues
            </Button>
            <Button
              type="button"
              onClick={() => navigate('/parent')}
              className="bg-emerald-500 hover:bg-emerald-600 text-white"
            >
              👨‍👩‍👧 Për Prindër
            </Button>
          </div>

          {/* Demo Credentials */}
          <div className="mt-6 p-4 bg-blue-50 rounded-lg">
            <p className="text-sm font-semibold text-blue-900 mb-2">
              📝 Kredenciale Demo:
            </p>
            <div className="text-xs text-blue-800 space-y-1">
              <p><strong>Mësuese:</strong> teuta.molla@albot.edu</p>
              <p><strong>Prind:</strong> parent.aldi@albot.edu</p>
              <p><strong>Nxënës:</strong> aldi@student.albot.edu</p>
              <p><strong>Password:</strong> albot2024</p>
            </div>
          </div>

          {/* Landing Page Link */}
          <div className="mt-4 text-center">
            <button
              onClick={() => navigate('/home')}
              className="text-sm text-blue-600 hover:text-blue-800 underline"
            >
              ← Kthehu te Faqja Kryesore
            </button>
          </div>

          {/* Footer */}
          <div className="mt-4 text-center text-sm text-gray-500">
            <p>© 2024 ALBOT EDU - Sistemi Edukativ Shqiptar</p>
          </div>
        </CardContent>
      </Card>
    </div>
  );
}
