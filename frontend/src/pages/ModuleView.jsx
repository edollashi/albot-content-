import { useState, useEffect } from "react";
import { useParams, useNavigate } from "react-router-dom";
import axios from "axios";
import { API } from "../App";
import { Button } from "../components/ui/button";
import { ArrowLeft, PlayCircle } from "lucide-react";
import { toast } from "sonner";

export default function ModuleView() {
  const { moduleId } = useParams();
  const navigate = useNavigate();
  const [user, setUser] = useState(null);
  const [module, setModule] = useState(null);
  const [quizzes, setQuizzes] = useState([]);
  const [loading, setLoading] = useState(true);
  
  // Get userId from URL params if present
  const searchParams = new URLSearchParams(window.location.search);
  const userIdParam = searchParams.get('userId');

  useEffect(() => {
    let userData = localStorage.getItem("albot_user");
    if (!userData) {
      // Create a temporary user if none exists
      const tempUser = {
        id: userIdParam || "temp-user-" + Date.now(),
        name: "Guest Student",
        age_group: null, // No age filtering
        language: "sq"
      };
      localStorage.setItem("albot_user", JSON.stringify(tempUser));
      userData = JSON.stringify(tempUser);
    }
    
    setUser(JSON.parse(userData));
    loadData();
  }, [moduleId]);

  const loadData = async () => {
    try {
      const userData = JSON.parse(localStorage.getItem("albot_user"));
      const [moduleRes, quizzesRes] = await Promise.all([
        axios.get(`${API}/modules/${moduleId}`),
        axios.get(`${API}/quizzes`, { 
          params: { 
            module_id: moduleId,
            age_group: userData.age_group  // Pass age_group to filter quizzes
          } 
        })
      ]);
      
      setModule(moduleRes.data);
      setQuizzes(quizzesRes.data);
    } catch (error) {
      console.error(error);
      toast.error("Loading error");
    }
    setLoading(false);
  };

  const handleQuizStart = (quizId) => {
    // Use Interactive Quiz for young children (age 3-10)
    if (user.age_group === "3-5" || user.age_group === "6-10") {
      navigate(`/interactive-quiz/${quizId}`);
    } else {
      navigate(`/quiz/${quizId}`);
    }
  };

  if (!user || loading) return (
    <div className="min-h-screen flex items-center justify-center">
      <div className="animate-spin w-12 h-12 border-4 border-blue-500 border-t-transparent rounded-full"></div>
    </div>
  );

  return (
    <div className="min-h-screen bg-gradient-to-br from-violet-100 via-purple-50 to-fuchsia-100">
      {/* Header */}
      <div className="bg-white/80 backdrop-blur-sm border-b border-gray-200 sticky top-0 z-50">
        <div className="container mx-auto px-4 py-4">
          <Button
            data-testid="back-btn"
            variant="ghost"
            onClick={() => navigate("/subjects")}
            className="flex items-center gap-2"
          >
            <ArrowLeft className="w-5 h-5" />
            {user.language === "sq" ? "Prapa" : "Back"}
          </Button>
        </div>
      </div>

      <div className="container mx-auto px-4 py-12">
        {/* Module Info */}
        <div className="max-w-4xl mx-auto mb-12 text-center">
          <h1 className="text-4xl sm:text-5xl font-bold mb-4" style={{fontFamily: 'Fredoka'}}>
            <span className="bg-gradient-to-r from-violet-600 to-fuchsia-600 bg-clip-text text-transparent">
              {user.language === "sq" ? module?.name_sq : module?.name_en}
            </span>
          </h1>
          <p className="text-gray-600 text-lg">
            {user.language === "sq" ? module?.description_sq : module?.description_en}
          </p>
        </div>

        {/* Quizzes */}
        <div className="max-w-3xl mx-auto">
          <h2 className="text-2xl font-bold mb-6" style={{fontFamily: 'Fredoka'}}>
            {user.language === "sq" ? "Kuizet" : "Quizzes"}
          </h2>
          
          {quizzes.length === 0 ? (
            <div className="bg-white rounded-3xl shadow-lg p-12 text-center">
              <p className="text-gray-500 text-lg">
                {user.language === "sq" ? "Kuizet vijnë së shpejti!" : "Quizzes coming soon!"}
              </p>
            </div>
          ) : (
            <div className="space-y-4">
              {quizzes.map((quiz, index) => (
                <div
                  key={quiz.id}
                  data-testid={`quiz-card-${quiz.id}`}
                  className="bg-white rounded-2xl shadow-lg p-6 hover:shadow-xl transition-all animate-fadeIn"
                  style={{animationDelay: `${index * 0.1}s`}}
                >
                  <div className="flex items-center justify-between">
                    <div className="flex-1">
                      <h3 className="text-xl font-bold mb-2" style={{fontFamily: 'Fredoka'}}>
                        {user.language === "sq" ? quiz.title_sq : quiz.title_en}
                      </h3>
                      <div className="flex items-center gap-3 text-sm text-gray-600">
                        <span className="px-3 py-1 bg-blue-100 text-blue-700 rounded-full font-semibold">
                          {quiz.questions.length} {user.language === "sq" ? "pyetje" : "questions"}
                        </span>
                        <span className="px-3 py-1 bg-green-100 text-green-700 rounded-full font-semibold capitalize">
                          {quiz.difficulty}
                        </span>
                      </div>
                    </div>
                    
                    <Button
                      data-testid={`start-quiz-btn-${quiz.id}`}
                      onClick={() => handleQuizStart(quiz.id)}
                      className="bg-gradient-to-r from-violet-500 to-fuchsia-500 hover:from-violet-600 hover:to-fuchsia-600 text-white rounded-xl px-6 py-6"
                    >
                      <PlayCircle className="w-5 h-5 mr-2" />
                      {user.language === "sq" ? "Fillo" : "Start"}
                    </Button>
                  </div>
                </div>
              ))}
            </div>
          )}
        </div>
      </div>
    </div>
  );
}