import { useState, useEffect } from 'react';
import { useParams, useNavigate } from 'react-router-dom';
import { ArrowLeft, ArrowRight, Check, Award, BookOpen, Clock, Target } from 'lucide-react';

const LessonViewer = () => {
  const { lessonId } = useParams();
  const navigate = useNavigate();
  
  const [lesson, setLesson] = useState(null);
  const [currentSlide, setCurrentSlide] = useState(0);
  const [answers, setAnswers] = useState({});
  const [showFeedback, setShowFeedback] = useState(false);
  const [isCorrect, setIsCorrect] = useState(false);
  const [score, setScore] = useState(0);
  const [completed, setCompleted] = useState(false);
  const [loading, setLoading] = useState(true);
  const [user, setUser] = useState(null);

  const BACKEND_URL = process.env.REACT_APP_BACKEND_URL || '';

  useEffect(() => {
    const userData = JSON.parse(localStorage.getItem('albot_user') || '{}');
    setUser(userData);
    fetchLesson();
  }, [lessonId]);

  const fetchLesson = async () => {
    try {
      const response = await fetch(`${BACKEND_URL}/api/school/lessons/${lessonId}`);
      const data = await response.json();
      setLesson(data);
      setLoading(false);
    } catch (error) {
      console.error('Error fetching lesson:', error);
      setLoading(false);
    }
  };

  const handleAnswer = (answer) => {
    // Safety check
    if (!lesson || !lesson.slides || !lesson.slides[currentSlide]) {
      console.error('Lesson or slide not found');
      return;
    }
    
    const slide = lesson.slides[currentSlide];
    const slideType = slide.slide_type || slide.type;
    
    if (slideType === 'question' || slideType === 'practice') {
      setAnswers({ ...answers, [`slide_${currentSlide}`]: answer });
      
      // If no correct_answer is defined, treat as free text (no validation)
      if (!slide.correct_answer) {
        // For practice exercises with no validation, just move to next slide
        setTimeout(() => handleNext(), 500);
        return;
      }
      
      // Check if correct with flexible validation
      const correct = validateAnswer(answer, slide.correct_answer, slide.question_sq);
      setIsCorrect(correct);
      setShowFeedback(true);
      
      if (correct) {
        setScore(score + 1);
      }

      // Save progress to backend
      saveProgress(answer);
    }
  };

  // Flexible answer validation
  const validateAnswer = (userAnswer, correctAnswer, question = '') => {
    // Direct match
    if (userAnswer === correctAnswer) return true;
    
    // For ordering/sorting questions, accept multiple formats
    const questionLower = (question || '').toLowerCase();
    if (questionLower.includes('renditi') || questionLower.includes('order')) {
      // Normalize both answers by removing spaces and symbols
      const normalizeOrder = (str) => {
        return String(str)
          .replace(/\s/g, '') // Remove spaces
          .replace(/</g, ',')  // Replace < with ,
          .replace(/>/g, ',')  // Replace > with ,
          .replace(/,+/g, ',') // Replace multiple commas with single
          .replace(/^,|,$/g, ''); // Remove leading/trailing commas
      };
      
      const userNormalized = normalizeOrder(userAnswer);
      const correctNormalized = normalizeOrder(correctAnswer);
      
      return userNormalized === correctNormalized;
    }
    
    // For fill-in-the-blank with numbers, be more flexible
    if (typeof correctAnswer === 'number' && !isNaN(userAnswer)) {
      return Number(userAnswer) === Number(correctAnswer);
    }
    
    return false;
  };

  const saveProgress = async (answer) => {
    if (!user?.id) return;

    try {
      await fetch(`${BACKEND_URL}/api/school/lessons/progress`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({
          user_id: user.id,
          lesson_id: lessonId,
          current_slide: currentSlide + 1,
          answer: answer,
          slide_number: currentSlide + 1
        })
      });
    } catch (error) {
      console.error('Error saving progress:', error);
    }
  };

  const handleNext = () => {
    // Safety check
    if (!lesson || !lesson.slides) {
      console.error('Lesson not loaded');
      return;
    }
    
    if (currentSlide < lesson.slides.length - 1) {
      setCurrentSlide(currentSlide + 1);
      setShowFeedback(false);
      setIsCorrect(false);
    } else {
      // Lesson complete
      completeLesson();
    }
  };

  const completeLesson = async () => {
    setCompleted(true);
    
    if (!user?.id) return;

    try {
      const response = await fetch(`${BACKEND_URL}/api/school/lessons/complete`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({
          user_id: user.id,
          lesson_id: lessonId,
          score: score
        })
      });
      const data = await response.json();
      console.log('Lesson completed:', data);
    } catch (error) {
      console.error('Error completing lesson:', error);
    }
  };

  const goToSlide = (index) => {
    if (index <= currentSlide || index === 0) {
      setCurrentSlide(index);
      setShowFeedback(false);
    }
  };

  if (loading) {
    return (
      <div className="min-h-screen bg-gradient-to-br from-blue-50 via-purple-50 to-pink-50 flex items-center justify-center">
        <div className="animate-spin rounded-full h-16 w-16 border-t-4 border-blue-500"></div>
      </div>
    );
  }

  if (!lesson) {
    return (
      <div className="min-h-screen bg-gradient-to-br from-blue-50 via-purple-50 to-pink-50 flex items-center justify-center">
        <div className="text-center">
          <h1 className="text-2xl font-bold mb-4">Mësimi nuk u gjet</h1>
          <button
            onClick={() => navigate(-1)}
            className="px-6 py-2 bg-blue-500 text-white rounded-lg hover:bg-blue-600"
          >
            Kthehu Mbrapa
          </button>
        </div>
      </div>
    );
  }

  if (completed) {
    const totalQuestions = lesson.total_questions || 0;
    const percentage = totalQuestions > 0 ? Math.round((score / totalQuestions) * 100) : 100;
    
    return (
      <div className="min-h-screen bg-gradient-to-br from-blue-50 via-purple-50 to-pink-50 flex items-center justify-center p-4">
        <div className="bg-white rounded-2xl shadow-2xl p-8 max-w-2xl w-full text-center">
          <Award className="w-24 h-24 text-yellow-500 mx-auto mb-4" />
          <h1 className="text-4xl font-bold mb-4">Urime! 🎉</h1>
          <p className="text-xl mb-6">Përfundove mësimin: {lesson.title_sq || lesson.title}</p>
          
          <div className="bg-gradient-to-r from-blue-100 to-purple-100 rounded-xl p-6 mb-6">
            <div className="text-4xl font-bold text-blue-600 mb-2">Mësim i Përfunduar!</div>
            <div className="text-lg text-gray-700 mt-2">Ke përfunduar {lesson.slides?.length || 0} slide</div>
            {totalQuestions > 0 && (
              <>
                <div className="text-6xl font-bold text-blue-600 mb-2 mt-4">{score}/{totalQuestions}</div>
                <div className="text-lg text-gray-700">Përgjigje të sakta</div>
                <div className="text-3xl font-bold text-purple-600 mt-2">{percentage}%</div>
              </>
            )}
          </div>

          <div className="flex gap-4 justify-center flex-wrap">
            <button
              onClick={() => {
                // Get subject_id from lesson data
                const subject = lesson?.subject_id || 'albanian';
                navigate(`/subject/${subject}/lessons`);
              }}
              className="px-6 py-3 bg-green-500 text-white rounded-lg hover:bg-green-600 flex items-center gap-2"
            >
              <BookOpen className="w-5 h-5" />
              Mësimet e Gjuhës Shqipe
            </button>
            <button
              onClick={() => {
                // Navigate back to lessons list instead of dashboard to avoid blank page
                const subject = lesson?.subject_id || 'albanian';
                window.location.href = `/subject/${subject}/lessons`;
              }}
              className="px-6 py-3 bg-blue-500 text-white rounded-lg hover:bg-blue-600"
            >
              Kthehu te Mësimet
            </button>
            <button
              onClick={() => window.location.reload()}
              className="px-6 py-3 bg-purple-500 text-white rounded-lg hover:bg-purple-600"
            >
              Përsërit Mësimin
            </button>
          </div>
        </div>
      </div>
    );
  }

  // Safety check before rendering
  if (!lesson || !lesson.slides || lesson.slides.length === 0) {
    return (
      <div className="min-h-screen flex items-center justify-center">
        <div className="text-center">
          <div className="text-2xl font-bold text-gray-600 mb-4">Mësimi nuk u gjet</div>
          <button
            onClick={() => navigate(-1)}
            className="px-6 py-3 bg-blue-500 text-white rounded-lg hover:bg-blue-600"
          >
            Kthehu Mbrapa
          </button>
        </div>
      </div>
    );
  }

  if (currentSlide >= lesson.slides.length) {
    // Reset to last slide if somehow we went over
    setCurrentSlide(lesson.slides.length - 1);
    return null;
  }

  const slide = lesson.slides[currentSlide];
  const language = user?.language || 'sq';

  return (
    <div className="min-h-screen bg-gradient-to-br from-blue-50 via-purple-50 to-pink-50">
      {/* Header */}
      <div className="bg-white shadow-md sticky top-0 z-10">
        <div className="container mx-auto px-4 py-4">
          <div className="flex items-center justify-between mb-2">
            <button
              onClick={() => navigate(-1)}
              className="flex items-center gap-2 text-blue-600 hover:text-blue-800"
            >
              <ArrowLeft className="w-5 h-5" />
              Kthehu
            </button>
            
            <div className="flex items-center gap-4 text-sm text-gray-600">
              <div className="flex items-center gap-1">
                <Clock className="w-4 h-4" />
                <span>{lesson.estimated_time} min</span>
              </div>
              <div className="flex items-center gap-1">
                <Target className="w-4 h-4" />
                <span>{score}/{lesson.total_questions}</span>
              </div>
            </div>
          </div>

          {/* Progress bar */}
          <div className="w-full bg-gray-200 rounded-full h-3">
            <div
              className="bg-gradient-to-r from-blue-500 to-purple-500 h-3 rounded-full transition-all duration-500"
              style={{ width: `${((currentSlide + 1) / lesson.slides.length) * 100}%` }}
            ></div>
          </div>
          
          <div className="text-center mt-2">
            <h2 className="text-xl font-bold">{lesson.chapter_number}: {lesson.title_sq}</h2>
            <p className="text-sm text-gray-600">Slide {currentSlide + 1} / {lesson.slides.length}</p>
          </div>
        </div>
      </div>

      <div className="container mx-auto px-4 py-8">
        <div className="flex gap-6">
          {/* Sidebar - Slide Navigation */}
          <div className="w-48 bg-white rounded-xl shadow-lg p-4 h-fit sticky top-24">
            <h3 className="font-bold mb-3 text-gray-700">Slides</h3>
            <div className="space-y-2">
              {lesson.slides.map((s, idx) => (
                <button
                  key={idx}
                  onClick={() => goToSlide(idx)}
                  className={`w-full text-left px-3 py-2 rounded-lg text-sm transition-all ${
                    idx === currentSlide
                      ? 'bg-blue-500 text-white font-bold'
                      : idx < currentSlide
                      ? 'bg-green-100 text-green-800 hover:bg-green-200'
                      : 'bg-gray-100 text-gray-400 cursor-not-allowed'
                  }`}
                  disabled={idx > currentSlide && idx !== 0}
                >
                  {idx + 1}. {s.slide_type === 'teaching' ? '📖' : s.slide_type === 'question' ? '❓' : '✏️'}
                </button>
              ))}
            </div>
          </div>

          {/* Main Content Area */}
          <div className="flex-1">
            <div className="bg-white rounded-2xl shadow-2xl p-8">
              {/* Slide Title */}
              {slide.title_sq && (
                <h2 className="text-3xl font-bold mb-6 text-blue-600">
                  {language === 'sq' ? slide.title_sq : slide.title_en}
                </h2>
              )}

              {/* Slide Content */}
              <div className="mb-8">
                <p className="text-lg leading-relaxed">
                  {language === 'sq' ? slide.content_sq : slide.content_en}
                </p>
              </div>

              {/* Image if available */}
              {slide.image_url && (
                <div className="mb-8 text-center">
                  <div className="inline-block p-4 bg-gray-100 rounded-xl">
                    <div className="text-6xl">🎲</div>
                    <p className="text-sm text-gray-500 mt-2">{slide.image_url}</p>
                  </div>
                </div>
              )}

              {/* Question Section */}
              {((slide.slide_type === 'question' || slide.type === 'question') || 
                (slide.slide_type === 'practice' || slide.type === 'practice')) && (
                <div className="mt-8 p-6 bg-blue-50 rounded-xl">
                  <h3 className="text-xl font-bold mb-4 text-blue-800">
                    {language === 'sq' ? slide.question_sq : slide.question_en}
                  </h3>

                  {/* Multiple Choice */}
                  {slide.question_type === 'multiple_choice' && (
                    <div className="space-y-3">
                      {slide.options.map((option, idx) => (
                        <button
                          key={idx}
                          onClick={() => !showFeedback && handleAnswer(option)}
                          disabled={showFeedback}
                          className={`w-full text-left p-4 rounded-lg border-2 transition-all ${
                            showFeedback
                              ? option === slide.correct_answer
                                ? 'bg-green-100 border-green-500 text-green-800'
                                : answers[`slide_${currentSlide}`] === option
                                ? 'bg-red-100 border-red-500 text-red-800'
                                : 'bg-white border-gray-300'
                              : 'bg-white border-gray-300 hover:border-blue-500 hover:bg-blue-50 cursor-pointer'
                          }`}
                        >
                          {option}
                        </button>
                      ))}
                    </div>
                  )}

                  {/* Fill in the blank & Sequence */}
                  {(slide.question_type === 'fill_blank' || slide.question_type === 'sequence') && !showFeedback && (
                    <div className="space-y-4">
                      <input
                        type="text"
                        placeholder="Shkruaj përgjigjen..."
                        className="w-full p-4 text-xl border-2 border-gray-300 rounded-lg focus:border-blue-500 focus:outline-none"
                        onKeyPress={(e) => {
                          if (e.key === 'Enter' && e.target.value) {
                            handleAnswer(e.target.value);
                          }
                        }}
                      />
                      <button
                        onClick={(e) => {
                          const input = e.target.previousElementSibling;
                          if (input.value) handleAnswer(input.value);
                        }}
                        className="px-6 py-3 bg-blue-500 text-white rounded-lg hover:bg-blue-600 font-bold"
                      >
                        Kontrollo
                      </button>
                    </div>
                  )}

                  {/* Feedback */}
                  {showFeedback && (
                    <div className={`mt-6 p-4 rounded-xl ${isCorrect ? 'bg-green-100' : 'bg-red-100'}`}>
                      <div className="flex items-center gap-2 mb-2">
                        {isCorrect ? (
                          <>
                            <Check className="w-6 h-6 text-green-600" />
                            <span className="text-xl font-bold text-green-800">Saktë! 🎉</span>
                          </>
                        ) : (
                          <>
                            <span className="text-xl font-bold text-red-800">Jo saktë</span>
                          </>
                        )}
                      </div>
                      {slide.explanation_sq && (
                        <p className="text-gray-700 mt-2">
                          {language === 'sq' ? slide.explanation_sq : slide.explanation_en}
                        </p>
                      )}
                    </div>
                  )}
                </div>
              )}

              {/* Navigation */}
              <div className="mt-8 flex justify-center">
                {/* Show next button:
                    - For slides WITH validation (has options AND correct_answer): wait for feedback
                    - For all other slides: always show immediately
                */}
                {(
                  // If slide has validation (options array AND correct_answer), wait for feedback
                  (slide.options && slide.options.length > 0 && slide.correct_answer !== null && slide.correct_answer !== undefined && showFeedback) ||
                  // Otherwise (no options or no correct_answer), always show the button immediately
                  (!slide.options || slide.options.length === 0 || slide.correct_answer === null || slide.correct_answer === undefined)
                ) && (
                  <button
                    onClick={handleNext}
                    className="px-8 py-4 bg-gradient-to-r from-blue-500 to-purple-600 text-white rounded-xl hover:from-blue-600 hover:to-purple-700 font-bold text-xl shadow-lg transform hover:scale-105 transition-all flex items-center gap-3"
                  >
                    {currentSlide === lesson.slides.length - 1 ? (
                      <>
                        <Check className="w-6 h-6" />
                        Përfundo Mësimin
                      </>
                    ) : (
                      <>
                        Vazhdo
                        <ArrowRight className="w-6 h-6" />
                      </>
                    )}
                  </button>
                )}
              </div>
            </div>
          </div>
        </div>
      </div>
    </div>
  );
};

export default LessonViewer;
