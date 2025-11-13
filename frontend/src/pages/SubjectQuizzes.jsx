import { useState, useEffect } from "react";
import { useParams, useNavigate, useSearchParams } from "react-router-dom";
import axios from "axios";
import { API } from "../App";
import { Button } from "../components/ui/button";
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from "../components/ui/card";
import { ArrowLeft, PlayCircle, Clock, Target } from "lucide-react";
import { toast } from "sonner";

export default function SubjectQuizzes() {
  const { subjectId } = useParams();
  const navigate = useNavigate();
  const [searchParams] = useSearchParams();
  const userId = searchParams.get('userId');
  const [user, setUser] = useState(null);
  const [quizzes, setQuizzes] = useState([]);
  const [subject, setSubject] = useState(null);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    loadUserAndQuizzes();
  }, [subjectId, userId]);

  const loadUserAndQuizzes = async () => {
    try {
      if (userId) {
        // Load real user from backend
        const res = await axios.get(`${API}/attendance-grades/users/${userId}`);
        const userData = res.data;
        // Force Albanian language for real users
        userData.language = "sq";
        setUser(userData);
        
        // Determine age group based on grade or use default
        const ageGroup = userData.grade <= 5 ? "6-10" : userData.grade <= 10 ? "11-14" : "15-18";
        loadQuizzes(ageGroup);
      } else {
        // No userId provided - redirect to login
        toast.error("Ju lutem bëni login!");
        navigate("/login");
        return;
      }
    } catch (error) {
      console.error("Error loading user:", error);
      toast.error("Gabim në ngarkimin e të dhënave");
    }
  };

  const loadQuizzes = async (ageGroup) => {
    try {
      // Load subject info
      const subjectRes = await axios.get(`${API}/subjects`, {
        params: { age_group: ageGroup }
      });
      const currentSubject = subjectRes.data.find(s => s.id === subjectId);
      setSubject(currentSubject);

      // Load ALL quizzes for this subject and age group
      const quizzesRes = await axios.get(`${API}/quizzes`, {
        params: {
          subject_id: subjectId,
          age_group: ageGroup
        }
      });
      
      // Filter quizzes based on user's grade
      let filteredQuizzes = quizzesRes.data;
      if (user && user.grade && user.grade <= 2) {
        // For Grade 1-2 students, be very selective - only basic arithmetic
        // Prioritize quizzes with grade_level field matching their grade
        filteredQuizzes = quizzesRes.data.filter(quiz => {
          // First check difficulty
          const isEasyOrBeginner = quiz.difficulty === 'easy' || quiz.difficulty === 'beginner';
          if (!isEasyOrBeginner) return false;
          
          // Strongly prefer quizzes marked for this grade level
          if (quiz.grade_level === user.grade) {
            return true;
          }
          
          // For Grade 1-2, only allow very basic topics
          const title = (quiz.title_sq || quiz.title_en || '').toLowerCase();
          const quiz_id = quiz.quiz_id || '';
          
          // Exclude anything too advanced for Grade 2
          const isAdvanced = 
            title.includes('3-shifrorë') ||       // 3-digit numbers
            title.includes('5-shifrorë') ||       // 5-digit numbers
            title.includes('bartje') ||           // carrying/borrowing
            title.includes('shumëzim') ||         // multiplication (too early)
            title.includes('shumëfishim') ||      // multiplication
            title.includes('pjesëtim') ||         // division (too early)
            title.includes('rrumbullakosje') ||   // rounding (too advanced)
            title.includes('sipërfaqja') ||       // area (too advanced)
            title.includes('perimetri') ||        // perimeter (too advanced)
            quiz_id.includes('quick');            // quick math drills (may be too fast)
          
          return !isAdvanced;
        });
        console.log(`Filtered ${quizzesRes.data.length} quizzes to ${filteredQuizzes.length} basic quizzes for Grade ${user.grade}`);
      } else if (user && user.grade && user.grade === 3) {
        // For Grade 3, allow easy quizzes but still exclude very advanced ones
        filteredQuizzes = quizzesRes.data.filter(quiz => {
          const isEasyOrBeginner = quiz.difficulty === 'easy' || quiz.difficulty === 'beginner';
          if (!isEasyOrBeginner) return false;
          
          const title = (quiz.title_sq || quiz.title_en || '').toLowerCase();
          const isAdvanced = 
            title.includes('5-shifrorë') ||       // 5-digit numbers
            title.includes('bartje');             // carrying/borrowing
          
          return !isAdvanced;
        });
        console.log(`Filtered ${quizzesRes.data.length} quizzes to ${filteredQuizzes.length} age-appropriate quizzes for Grade ${user.grade}`);
      }
      
      setQuizzes(filteredQuizzes);
      
      if (quizzesRes.data.length === 0) {
        toast.info("Nuk ka kuize të disponueshme për këtë lëndë akoma!");
      }
    } catch (error) {
      console.error(error);
      toast.error("Gabim në ngarkim");
    }
    setLoading(false);
  };

  const handleQuizStart = (quiz) => {
    // Use quiz_id field (now correctly returned from backend)
    const quizId = quiz.quiz_id;
    if (!quizId) {
      console.error("Quiz missing quiz_id:", quiz);
      toast.error("Kuiz ID është i pavlefshëm!");
      return;
    }
    
    console.log("Starting quiz with ID:", quizId, "for user:", userId);
    
    // Always use Interactive Quiz (better for all ages)
    const userParam = userId ? `?userId=${userId}` : '';
    window.location.href = `/interactive-quiz/${quizId}${userParam}`;
  };

  const getDifficultyColor = (difficulty) => {
    const colors = {
      easy: "bg-green-100 text-green-700 border-green-300",
      medium: "bg-yellow-100 text-yellow-700 border-yellow-300",
      hard: "bg-red-100 text-red-700 border-red-300"
    };
    return colors[difficulty] || colors.easy;
  };

  if (loading) {
    return (
      <div className="min-h-screen flex items-center justify-center">
        <div className="animate-spin w-12 h-12 border-4 border-blue-500 border-t-transparent rounded-full"></div>
      </div>
    );
  }

  return (
    <div className="min-h-screen bg-gradient-to-br from-violet-100 via-purple-50 to-fuchsia-100">
      {/* Header */}
      <div className="bg-white/80 backdrop-blur-sm border-b border-gray-200 sticky top-0 z-50">
        <div className="container mx-auto px-4 py-4">
          <Button
            variant="ghost"
            onClick={() => userId ? navigate(`/subject-quizzes?userId=${userId}`) : navigate("/subjects")}
          >
            <ArrowLeft className="w-5 h-5 mr-2" />
            {user?.language === "sq" ? "Prapa" : "Back"}
          </Button>
        </div>
      </div>

      {/* Content */}
      <div className="container mx-auto px-4 py-8">
        {/* Subject Header */}
        <div className="text-center mb-8">
          <div className="text-6xl mb-4">{subject?.icon || "📚"}</div>
          <h1 className="text-4xl font-black mb-2" style={{fontFamily: 'Fredoka'}}>
            {user?.language === "sq" ? subject?.name_sq : subject?.name_en}
          </h1>
          <p className="text-lg text-gray-600">
            {quizzes.length} {quizzes.length === 1 ? 'kuiz' : 'kuize'} të disponueshme
          </p>
        </div>

        {/* Quizzes Grid */}
        {quizzes.length > 0 ? (
          <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6 max-w-6xl mx-auto">
            {quizzes.map((quiz, index) => (
              <Card
                key={quiz.quiz_id || index}
                className="hover:shadow-xl transition-all hover:-translate-y-1 border-2 cursor-pointer"
                onClick={() => handleQuizStart(quiz)}
              >
                <CardHeader>
                  <div className="flex items-start justify-between mb-2">
                    <div className={`px-3 py-1 rounded-full text-xs font-bold border-2 ${getDifficultyColor(quiz.difficulty)}`}>
                      {quiz.difficulty === 'easy' ? 'E Lehtë' : 
                       quiz.difficulty === 'medium' ? 'Mesatare' : 'E Vështirë'}
                    </div>
                  </div>
                  <CardTitle className="text-xl">
                    {user?.language === "sq" ? quiz.title_sq : quiz.title_en}
                  </CardTitle>
                </CardHeader>
                <CardContent>
                  <div className="flex items-center gap-4 text-sm text-gray-600 mb-4">
                    <div className="flex items-center gap-1">
                      <Target className="w-4 h-4" />
                      <span>{quiz.questions?.length || 10} pyetje</span>
                    </div>
                    <div className="flex items-center gap-1">
                      <Clock className="w-4 h-4" />
                      <span>~{(quiz.questions?.length || 10) * 1} min</span>
                    </div>
                  </div>
                  <Button className="w-full bg-gradient-to-r from-purple-600 to-pink-600 hover:from-purple-700 hover:to-pink-700">
                    <PlayCircle className="w-5 h-5 mr-2" />
                    {user?.language === "sq" ? "Fillo Kuizin" : "Start Quiz"}
                  </Button>
                </CardContent>
              </Card>
            ))}
          </div>
        ) : (
          <div className="text-center py-20">
            <div className="text-6xl mb-4">📚</div>
            <h3 className="text-2xl font-bold text-gray-700 mb-2">
              Nuk ka kuize akoma
            </h3>
            <p className="text-gray-600">
              Kuizet për këtë lëndë do të shtohen së shpejti!
            </p>
          </div>
        )}
      </div>
    </div>
  );
}
