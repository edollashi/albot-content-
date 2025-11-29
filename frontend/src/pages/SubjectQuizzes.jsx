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
        loadQuizzes(ageGroup, userData);  // Pass userData to loadQuizzes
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

  const loadQuizzes = async (ageGroup, userData = null) => {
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
      const currentUser = userData || user;
      if (currentUser && currentUser.grade && (parseInt(currentUser.grade) <= 2 || currentUser.grade <= 2)) {
        // For Grade 1-2: Use WHITELIST approach for reliability
        // Only allow specific quiz_ids that are appropriate for very young students
        const grade2ApprovedQuizIds = [
          // MATH - Grade 2 (expanded with 6 new quizzes)
          'math_grade2_addition_10',     // Mbledhja deri në 10
          'math_grade2_addition_20',     // Mbledhja deri në 20
          'math_grade2_subtraction_10',  // Zbritja deri në 10
          // NEW Math Quizzes
          'math_grade2_subtraction_20',  // Zbritja deri në 20
          'math_grade2_numbers_100',     // Numrat deri në 100
          'math_grade2_comparison',      // Krahasimi i Numrave
          'math_grade2_word_problems',   // Problemet e Thjeshta
          'math_grade2_multiplication',  // Shumëzimi me 2, 5, 10
          'math_grade2_measurement',     // Matjet Bazike
          'math_grade2_addition_100',
          'math_grade2_odd_even',        // Numrat Tek dhe Çift
          'math_grade2_compare',         // Krahasimi i Numrave
          'math_grade2_place_value',     // Njësitë dhe Dhjetëshet
          'math_grade2_skip_counting',   // Numërimi me Hapa
          // MATH - Basic foundational topics
          'math_4_u5_q1',  // Matjet - Gjatësia
          'math_4_u6_q1',  // Matjet - Masa
          'math_4_u7_q1',  // Matja e Kohës
          'math_4_u8_q1',  // Figurat Gjeometrike
          // SCIENCE - Grade 2 nature & animals
          'science_grade2_animals',      // Kafshët Rreth Nesh
          'science_grade2_plants',       // Bimët Rreth Nesh
          // SCIENCE - Grade 2 (expanded)
          'science_grade2_body',         // Trupi Ynë (old)
          'science_grade2_seasons',      // Stinët dhe Moti (old)
          'science_grade2_water',        // Uji (old)
          'science_grade2_food_health',  // Ushqimi dhe Shëndeti (old)
          'science_grade2_environment',  // Mjedisi dhe Pastrimi (old)
          'science_grade2_day_night',    // Dita dhe Nata (old)
          'science_grade2_senses',       // Shqisat Tona (old)
          // NEW Science Quizzes
          'science_grade2_body_organs',  // Trupi Ynë dhe Organet
          'science_grade2_five_senses',  // Pesë Shqisat Tona
          'science_grade2_healthy_food', // Ushqimi i Shëndetshëm
          'science_grade2_animals_habitats', // Kafshët dhe Habitatet
          'science_grade2_plants_parts', // Bimët dhe Pjesët e Tyre
          'science_grade2_water_cycle',  // Uji dhe Cikli i Ujit
          'science_grade2_sun_moon_stars', // Dielli, Hëna dhe Yjet
          'science_grade2_seasons',      // Stinët e Vitit
          // ALBANIAN - Grade 2 language basics (ALL QUIZZES)
          'albanian_grade2_fjalia',      // Fjalia - Si Formohet
          'albanian_grade2_fjala_ne_fjali', // Nga Fjala te Fjalia
          'albanian_grade2_shkronja_pika', // Shkronja e Madhe dhe Pika
          'albanian_grade2_emrat_nouns',   // Emrat - Emërtimi i Gjërave
          'albanian_grade2_reading_comprehension', // Kuptimi i Lexuarit
          'albanian_grade2_grammar',     // Gramatika
          'albanian_grade2_phonetics',   // Tingujt dhe Shkronjat
          'albanian_grade2_sentences',   // Ndërtimi i Fjalive
          'albanian_grade2_advanced',    // Gjuhë Shqipe - Përparim
          'albanian_grade2_advanced_2',  // Gjuhë Shqipe - Nivel i Lartë
          'albanian_grade2_nouns',       // Fjalët - Emrat
          'albanian_grade2_reading',     // Leximi - Fjali të Thjeshta
          'albanian_grade2_syllables',   // Tingujt dhe Rrokjet
          'albanian_grade2_letters',     // Shkronjat - Zanore dhe Bashkëtingëllore
          // ALBANIAN - Standard quizzes (alb_4_*)
          'alb_4_u1_q1',  // Emri - Bazat
          'alb_4_u2_q1',  // Mbiemri - Cilësitë
          'alb_4_u3_q1',  // Folja - Kohët e Foljes
          'alb_4_u4_q1',  // Kuptimi i Tekstit
          'alb_4_u5_q1',  // Sinonime dhe Antonime
          'alb_4_u6_q1',  // Poezia - Rima dhe Ritmi
          // ALBANIAN - Quick quizzes
          'alb_quick_1',  // Nyjat
          'alb_quick_2',  // Përemrat
          'alb_quick_3',  // Parafjalët
          'alb_quick_4',  // Familja
          'alb_quick_5',  // Ngjyrat
          'alb_quick_6',  // Numrat në Shqip
          // TECHNOLOGY - Grade 2 digital literacy
          'tech_grade2_computer_basics', // Bazat e Kompjuterit
          'tech_grade2_internet_safety', // Interneti dhe Siguria
          'tech_grade2_apps_games',      // Aplikacionet dhe Lojërat
          'tech_grade2_email_messages',   // Email dhe Mesazhet
          // NEW TECHNOLOGY QUIZZES
          'tech_grade2_computer_basics',  // Bazat e Kompjuterit
          'tech_grade2_coding_basics',    // Bazat e Programimit
          // HISTORY QUIZZES
          'history_grade2_albania_symbols',         // Simbolet Kombëtare
          'history_grade2_albania_heroes',          // Heronjtë Shqiptarë
          'history_grade2_albania_ancient',         // Ilirët
          'history_grade2_world_ancient_civilizations', // Civilizime të Lashta
          'history_grade2_world_explorers',         // Zbuluesit e Mëdhenj
          'history_grade2_world_important_people',  // Personalitete Botërore
          // ENGLISH - Grade 2
          'english_grade2_colors',
          'english_grade2_numbers',
          // CULTURE - Grade 2
          'culture_grade2_albania'
        ];
        
        filteredQuizzes = quizzesRes.data.filter(quiz => {
          // Only allow quizzes in the approved whitelist
          return grade2ApprovedQuizIds.includes(quiz.quiz_id);
        });
        
        console.log(`Grade ${currentUser.grade}: Filtered ${quizzesRes.data.length} quizzes to ${filteredQuizzes.length} approved quizzes using whitelist`);
      } else if (currentUser && currentUser.grade && (parseInt(currentUser.grade) === 3 || currentUser.grade === 3)) {
        // For Grade 3: Allow easy quizzes, exclude very advanced ones
        filteredQuizzes = quizzesRes.data.filter(quiz => {
          const isEasyOrBeginner = quiz.difficulty === 'easy' || quiz.difficulty === 'beginner';
          if (!isEasyOrBeginner) return false;
          
          const quiz_id = quiz.quiz_id || '';
          // Exclude 5-digit operations and advanced multiplication
          const isAdvanced = 
            quiz_id.includes('u1_q5') ||  // 5-digit operations
            quiz_id.includes('u3_q4');    // Advanced multiplication
          
          return !isAdvanced;
        });
        console.log(`Grade ${currentUser.grade}: Filtered ${quizzesRes.data.length} quizzes to ${filteredQuizzes.length} age-appropriate quizzes`);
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
