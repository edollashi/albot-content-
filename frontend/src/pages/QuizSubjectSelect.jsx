import { useNavigate, useSearchParams } from "react-router-dom";
import { Card, CardContent } from "../components/ui/card";
import { Button } from "../components/ui/button";
import { ArrowLeft } from "lucide-react";
import StudentSidebar from "../components/StudentSidebar";
import { useState, useEffect } from "react";

const BACKEND_URL = process.env.REACT_APP_BACKEND_URL || "";

export default function QuizSubjectSelect() {
  const navigate = useNavigate();
  const [searchParams] = useSearchParams();
  const userId = searchParams.get('userId');
  const [student, setStudent] = useState(null);

  useEffect(() => {
    loadStudent();
  }, [userId]);

  const loadStudent = async () => {
    if (!userId) return;
    try {
      const res = await fetch(`${BACKEND_URL}/api/attendance-grades/users/${userId}`);
      if (res.ok) {
        setStudent(await res.json());
      }
    } catch (error) {
      console.error("Error loading student:", error);
    }
  };

  const subjects = [
    { id: "math", name: "Matematikë", icon: "🔢", color: "from-blue-500 to-purple-500", description: "Shumëzim, pjesëtim, thyesa" },
    { id: "science", name: "Shkencë", icon: "🔬", color: "from-green-500 to-teal-500", description: "Natyra, trupi, eksperimente" },
    { id: "albanian", name: "Gjuhë Shqipe", icon: "📖", color: "from-red-500 to-pink-500", description: "Gramatikë, lexim, shkrim" },
    { id: "english", name: "Anglisht", icon: "🇬🇧", color: "from-indigo-500 to-blue-500", description: "Fjalë, fjali, bashkëbisedim" },
    { id: "culture", name: "Kulturë", icon: "🎭", color: "from-orange-500 to-yellow-500", description: "Historia, traditat shqiptare" },
    { id: "technology", name: "Teknologji", icon: "💻", color: "from-purple-500 to-pink-500", description: "Kompjuteri, interneti, programim" },
    { id: "history", name: "Histori", icon: "🏛️", color: "from-amber-500 to-orange-500", description: "Historia shqiptare dhe botërore" }
  ];

  const handleLogout = () => {
    localStorage.removeItem("token");
    localStorage.removeItem("user");
    localStorage.removeItem("userId");
    navigate("/login");
  };

  return (
    <div className="flex min-h-screen bg-gradient-to-br from-blue-50 via-indigo-50 to-purple-50">
      <StudentSidebar user={student} onLogout={handleLogout} />
      
      <div className="flex-1 ml-0 lg:ml-72 p-6">
        <div className="max-w-6xl mx-auto">
          {/* Header */}
          <div className="flex items-center gap-4 mb-8">
            <Button
              variant="outline"
              size="icon"
              onClick={() => navigate(`/student/dashboard?studentId=${userId}`)}
            >
              <ArrowLeft className="w-5 h-5" />
            </Button>
            <div>
              <h1 className="text-4xl font-bold" style={{fontFamily: 'Fredoka'}}>
                📝 Zgjidhni Lëndën
              </h1>
              <p className="text-gray-600 mt-2">Cila lëndë dëshironi të praktikoni sot?</p>
            </div>
          </div>

          {/* Subjects Grid */}
          <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
            {subjects.map((subject) => (
              <Card
                key={subject.id}
                className="cursor-pointer hover:shadow-2xl transition-all transform hover:scale-105 border-2 hover:border-indigo-400"
                onClick={() => navigate(`/subject/${subject.id}/quizzes?userId=${userId}`)}
              >
                <CardContent className="p-6">
                  <div className={`w-full h-32 bg-gradient-to-br ${subject.color} rounded-xl flex items-center justify-center mb-4 shadow-lg`}>
                    <span className="text-6xl">{subject.icon}</span>
                  </div>
                  <h3 className="text-2xl font-bold text-center mb-2" style={{fontFamily: 'Fredoka'}}>
                    {subject.name}
                  </h3>
                  <p className="text-gray-600 text-center text-sm">
                    {subject.description}
                  </p>
                </CardContent>
              </Card>
            ))}
          </div>
        </div>
      </div>
    </div>
  );
}
