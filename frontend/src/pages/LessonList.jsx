import { useState, useEffect } from 'react';
import { useNavigate, useSearchParams } from 'react-router-dom';
import { BookOpen, Clock, Target, ArrowLeft, PlayCircle } from 'lucide-react';

const LessonList = () => {
  const [searchParams] = useSearchParams();
  const navigate = useNavigate();
  
  const subjectId = searchParams.get('subject');
  const grade = searchParams.get('grade');
  
  const [lessons, setLessons] = useState([]);
  const [loading, setLoading] = useState(true);
  const [user, setUser] = useState(null);

  const BACKEND_URL = process.env.REACT_APP_BACKEND_URL || '';

  useEffect(() => {
    const userData = JSON.parse(localStorage.getItem('albot_user') || '{}');
    setUser(userData);
    fetchLessons();
  }, [subjectId, grade]);

  const fetchLessons = async () => {
    try {
      let url = `${BACKEND_URL}/api/school/lessons?`;
      if (subjectId) url += `subject_id=${subjectId}&`;
      if (grade) url += `grade=${grade}`;
      
      const response = await fetch(url);
      const data = await response.json();
      setLessons(data);
      setLoading(false);
    } catch (error) {
      console.error('Error fetching lessons:', error);
      setLoading(false);
    }
  };

  const getSubjectName = () => {
    const subjects = {
      'math': { sq: 'Matematikë', en: 'Mathematics' },
      'albanian': { sq: 'Gjuhë Shqipe', en: 'Albanian' },
      'science': { sq: 'Shkencë', en: 'Science' }
    };
    return subjects[subjectId]?.[user?.language || 'sq'] || subjectId;
  };

  const getDifficultyColor = (difficulty) => {
    switch (difficulty) {
      case 'easy': return 'bg-green-100 text-green-800';
      case 'medium': return 'bg-yellow-100 text-yellow-800';
      case 'hard': return 'bg-red-100 text-red-800';
      default: return 'bg-gray-100 text-gray-800';
    }
  };

  const getDifficultyLabel = (difficulty) => {
    const labels = {
      'easy': { sq: 'E lehtë', en: 'Easy' },
      'medium': { sq: 'Mesatare', en: 'Medium' },
      'hard': { sq: 'E vështirë', en: 'Hard' }
    };
    return labels[difficulty]?.[user?.language || 'sq'] || difficulty;
  };

  if (loading) {
    return (
      <div className="min-h-screen bg-gradient-to-br from-blue-50 via-purple-50 to-pink-50 flex items-center justify-center">
        <div className="animate-spin rounded-full h-16 w-16 border-t-4 border-blue-500"></div>
      </div>
    );
  }

  return (
    <div className="min-h-screen bg-gradient-to-br from-blue-50 via-purple-50 to-pink-50 p-4">
      {/* Header */}
      <div className="container mx-auto max-w-6xl">
        <div className="mb-6">
          <button
            onClick={() => navigate(-1)}
            className="flex items-center gap-2 text-blue-600 hover:text-blue-800 mb-4"
          >
            <ArrowLeft className="w-5 h-5" />
            Kthehu Mbrapa
          </button>
          
          <div className="flex items-center gap-4 mb-2">
            <BookOpen className="w-10 h-10 text-blue-600" />
            <div>
              <h1 className="text-4xl font-bold text-gray-800">
                {getSubjectName()}
              </h1>
              <p className="text-gray-600">
                {grade ? `Klasa ${grade}` : 'Të gjitha klasat'}
              </p>
            </div>
          </div>
        </div>

        {/* Lessons Grid */}
        {lessons.length === 0 ? (
          <div className="text-center py-20">
            <BookOpen className="w-20 h-20 text-gray-400 mx-auto mb-4" />
            <h2 className="text-2xl font-bold text-gray-600 mb-2">
              Nuk ka mësime të disponueshme
            </h2>
            <p className="text-gray-500">
              Mësimet do të shtohen së shpejti!
            </p>
          </div>
        ) : (
          <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
            {lessons.map((lesson) => (
              <div
                key={lesson.lesson_id}
                className="bg-white rounded-2xl shadow-lg hover:shadow-2xl transition-all transform hover:-translate-y-1 overflow-hidden"
              >
                {/* Card Header */}
                <div className="bg-gradient-to-r from-blue-500 to-purple-600 p-6 text-white">
                  <div className="flex items-center justify-between mb-2">
                    <span className="text-sm font-bold bg-white/20 px-3 py-1 rounded-full">
                      {lesson.chapter_number}
                    </span>
                    <span className={`text-xs px-2 py-1 rounded-full ${getDifficultyColor(lesson.difficulty)} bg-white`}>
                      {getDifficultyLabel(lesson.difficulty)}
                    </span>
                  </div>
                  <h3 className="text-2xl font-bold mb-2">
                    {user?.language === 'en' ? (lesson.title_en || lesson.title) : (lesson.title_sq || lesson.title)}
                  </h3>
                </div>

                {/* Card Body */}
                <div className="p-6">
                  {/* Objectives */}
                  <div className="mb-4">
                    <h4 className="font-bold text-sm text-gray-600 mb-2">
                      📋 Objektivat:
                    </h4>
                    <ul className="text-sm text-gray-700 space-y-1">
                      {(
                        (user?.language === 'en' ? lesson.objectives_en : lesson.objectives_sq) ||
                        lesson.objectives ||
                        []
                      )
                        .slice(0, 2)
                        .map((obj, idx) => (
                          <li key={idx} className="flex items-start gap-2">
                            <span className="text-blue-500 mt-1">•</span>
                            <span>{obj}</span>
                          </li>
                        ))}
                    </ul>
                  </div>

                  {/* Stats */}
                  <div className="flex items-center justify-between text-sm text-gray-600 mb-4 pt-4 border-t border-gray-200">
                    <div className="flex items-center gap-2">
                      <Clock className="w-4 h-4" />
                      <span>{lesson.estimated_time} min</span>
                    </div>
                    <div className="flex items-center gap-2">
                      <Target className="w-4 h-4" />
                      <span>{lesson.total_questions} pyetje</span>
                    </div>
                  </div>

                  {/* Start Button */}
                  <button
                    onClick={() => navigate(`/lesson/${lesson.lesson_id || lesson.id}`)}
                    className="w-full bg-gradient-to-r from-blue-500 to-purple-600 text-white py-3 rounded-xl hover:from-blue-600 hover:to-purple-700 transition-all font-bold flex items-center justify-center gap-2"
                  >
                    <PlayCircle className="w-5 h-5" />
                    Fillo Mësimin
                  </button>
                </div>
              </div>
            ))}
          </div>
        )}
      </div>
    </div>
  );
};

export default LessonList;
