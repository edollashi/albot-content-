import { useState, useEffect } from 'react';
import { useParams, useNavigate } from 'react-router-dom';
import { motion, AnimatePresence } from 'framer-motion';
import confetti from 'canvas-confetti';
import { 
  ArrowLeft, ArrowRight, Check, Award, BookOpen, 
  Clock, Target, Star, Sparkles, Trophy, Heart 
} from 'lucide-react';

const InteractiveLessonViewer = () => {
  const { lessonId } = useParams();
  const navigate = useNavigate();
  
  const [lesson, setLesson] = useState(null);
  const [currentSlide, setCurrentSlide] = useState(0);
  const [answers, setAnswers] = useState({});
  const [showFeedback, setShowFeedback] = useState(false);
  const [isCorrect, setIsCorrect] = useState(false);
  const [score, setScore] = useState(0);
  const [coins, setCoins] = useState(0);
  const [completed, setCompleted] = useState(false);
  const [loading, setLoading] = useState(true);
  const [user, setUser] = useState(null);
  const [showCelebration, setShowCelebration] = useState(false);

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

  // 🎉 Confetti celebration
  const triggerConfetti = () => {
    const duration = 2000;
    const animationEnd = Date.now() + duration;
    const defaults = { startVelocity: 30, spread: 360, ticks: 60, zIndex: 9999 };

    function randomInRange(min, max) {
      return Math.random() * (max - min) + min;
    }

    const interval = setInterval(function() {
      const timeLeft = animationEnd - Date.now();

      if (timeLeft <= 0) {
        return clearInterval(interval);
      }

      const particleCount = 50 * (timeLeft / duration);
      confetti({
        ...defaults,
        particleCount,
        origin: { x: randomInRange(0.1, 0.3), y: Math.random() - 0.2 }
      });
      confetti({
        ...defaults,
        particleCount,
        origin: { x: randomInRange(0.7, 0.9), y: Math.random() - 0.2 }
      });
    }, 250);
  };

  // ✨ Stars celebration
  const triggerStars = () => {
    confetti({
      particleCount: 100,
      spread: 70,
      origin: { y: 0.6 },
      colors: ['#FFD700', '#FFA500', '#FF6B6B', '#4ECDC4', '#95E1D3']
    });
  };

  const handleAnswer = (answer) => {
    if (!lesson || !lesson.slides || !lesson.slides[currentSlide]) {
      return;
    }
    
    const slide = lesson.slides[currentSlide];
    const slideType = slide.slide_type || slide.type;
    
    if (slideType === 'question' || slideType === 'practice') {
      // Check if this is a practice slide without correct answer FIRST
      const isPracticeSlideWithoutAnswer = !slide.hasOwnProperty('correct_answer') || 
                                          slide.correct_answer === null || 
                                          slide.correct_answer === undefined || 
                                          slide.correct_answer === '';
      
      // If no correct_answer is defined, treat as free text (no validation)
      if (isPracticeSlideWithoutAnswer) {
        // For practice exercises, save answer and move to next slide immediately
        setAnswers({ ...answers, [`slide_${currentSlide}`]: answer });
        setShowFeedback(false); // Explicitly set to false
        saveProgress(answer);
        // Move to next slide immediately using setTimeout to ensure state updates
        setTimeout(() => {
          if (currentSlide < lesson.slides.length - 1) {
            setCurrentSlide(currentSlide + 1);
            setShowFeedback(false);
            setIsCorrect(false);
          }
        }, 0);
        return; // Important: exit here to prevent validation logic below
      }
      
      // For questions with correct answers, proceed with validation
      setAnswers({ ...answers, [`slide_${currentSlide}`]: answer });
      
      const correct = validateAnswer(answer, slide.correct_answer, slide.question_sq);
      setIsCorrect(correct);
      setShowFeedback(true);
      
      if (correct) {
        setScore(score + 1);
        setCoins(coins + 10);
        triggerStars(); // 🎉 Celebration for correct answer
      }

      saveProgress(answer);
    }
  };

  const validateAnswer = (userAnswer, correctAnswer, question = '') => {
    if (userAnswer === correctAnswer) return true;
    
    const questionLower = (question || '').toLowerCase();
    if (questionLower.includes('renditi') || questionLower.includes('order')) {
      const normalizeOrder = (str) => {
        return String(str)
          .replace(/\s/g, '')
          .replace(/</g, ',')
          .replace(/>/g, ',')
          .replace(/,+/g, ',')
          .replace(/^,|,$/g, '');
      };
      
      return normalizeOrder(userAnswer) === normalizeOrder(correctAnswer);
    }
    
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
          slide_number: currentSlide,
          answer: answer,
          is_correct: isCorrect
        })
      });
    } catch (error) {
      console.error('Error saving progress:', error);
    }
  };

  const handleNext = () => {
    if (!lesson || !lesson.slides) return;
    
    if (currentSlide < lesson.slides.length - 1) {
      setCurrentSlide(currentSlide + 1);
      setShowFeedback(false);
      setIsCorrect(false);
    } else {
      completeLesson();
    }
  };

  const completeLesson = async () => {
    setCompleted(true);
    setShowCelebration(true);
    triggerConfetti(); // 🎉 Big celebration for completing lesson
    
    if (!user?.id) return;

    try {
      await fetch(`${BACKEND_URL}/api/school/lessons/complete`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({
          user_id: user.id,
          lesson_id: lessonId,
          score: score,
          completed: true
        })
      });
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
      <div className="min-h-screen flex items-center justify-center bg-gradient-to-br from-purple-400 via-pink-400 to-red-400">
        <motion.div
          animate={{ rotate: 360 }}
          transition={{ duration: 1, repeat: Infinity, ease: "linear" }}
          className="text-white text-6xl"
        >
          🎨
        </motion.div>
      </div>
    );
  }

  if (!lesson) {
    return (
      <div className="min-h-screen flex items-center justify-center">
        <div className="text-center">
          <div className="text-6xl mb-4">😕</div>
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

  // Completion celebration screen
  if (showCelebration) {
    return (
      <motion.div
        initial={{ opacity: 0 }}
        animate={{ opacity: 1 }}
        className="min-h-screen flex items-center justify-center bg-gradient-to-br from-yellow-300 via-pink-300 to-purple-400"
      >
        <div className="text-center p-12 bg-white rounded-3xl shadow-2xl max-w-2xl">
          <motion.div
            initial={{ scale: 0 }}
            animate={{ scale: 1 }}
            transition={{ type: "spring", stiffness: 200 }}
            className="text-9xl mb-6"
          >
            🏆
          </motion.div>
          
          <motion.h1
            initial={{ y: 20, opacity: 0 }}
            animate={{ y: 0, opacity: 1 }}
            transition={{ delay: 0.2 }}
            className="text-5xl font-bold mb-4 text-transparent bg-clip-text bg-gradient-to-r from-purple-600 to-pink-600"
          >
            URIME! 🎉
          </motion.h1>
          
          <motion.p
            initial={{ y: 20, opacity: 0 }}
            animate={{ y: 0, opacity: 1 }}
            transition={{ delay: 0.3 }}
            className="text-2xl text-gray-700 mb-8"
          >
            E përfundove mësimin me sukses!
          </motion.p>

          <motion.div
            initial={{ y: 20, opacity: 0 }}
            animate={{ y: 0, opacity: 1 }}
            transition={{ delay: 0.4 }}
            className="grid grid-cols-3 gap-6 mb-8"
          >
            <div className="bg-gradient-to-br from-blue-400 to-blue-600 p-6 rounded-2xl text-white">
              <div className="text-5xl mb-2">⭐</div>
              <div className="text-3xl font-bold">{score}</div>
              <div className="text-sm">Përgjigje të sakta</div>
            </div>
            <div className="bg-gradient-to-br from-yellow-400 to-orange-500 p-6 rounded-2xl text-white">
              <div className="text-5xl mb-2">🪙</div>
              <div className="text-3xl font-bold">{coins}</div>
              <div className="text-sm">Monedha fituar</div>
            </div>
            <div className="bg-gradient-to-br from-green-400 to-emerald-600 p-6 rounded-2xl text-white">
              <div className="text-5xl mb-2">✅</div>
              <div className="text-3xl font-bold">{lesson.slides?.length || 0}</div>
              <div className="text-sm">Slides përfunduar</div>
            </div>
          </motion.div>

          <motion.div
            initial={{ y: 20, opacity: 0 }}
            animate={{ y: 0, opacity: 1 }}
            transition={{ delay: 0.5 }}
            className="flex gap-4 justify-center"
          >
            <button
              onClick={() => navigate('/lessons?subject=math&grade=2')}
              className="px-8 py-4 bg-gradient-to-r from-purple-500 to-pink-500 text-white rounded-xl font-bold text-lg hover:scale-105 transform transition-all shadow-lg"
            >
              Mësime të Tjera 📚
            </button>
            <button
              onClick={() => window.location.href = '/student-dashboard'}
              className="px-8 py-4 bg-gradient-to-r from-blue-500 to-cyan-500 text-white rounded-xl font-bold text-lg hover:scale-105 transform transition-all shadow-lg"
            >
              Dashboard 🏠
            </button>
          </motion.div>
        </div>
      </motion.div>
    );
  }

  if (!lesson.slides || lesson.slides.length === 0) {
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
    setCurrentSlide(lesson.slides.length - 1);
    return null;
  }

  const slide = lesson.slides[currentSlide];
  const slideType = slide.slide_type || slide.type;
  const language = user?.language || 'sq';

  return (
    <div className="min-h-screen bg-gradient-to-br from-purple-100 via-pink-100 to-blue-100">
      {/* Animated Header */}
      <motion.div 
        initial={{ y: -100 }}
        animate={{ y: 0 }}
        className="bg-white shadow-lg sticky top-0 z-10 border-b-4 border-purple-300"
      >
        <div className="container mx-auto px-4 py-4">
          <div className="flex items-center justify-between mb-3">
            <motion.button
              whileHover={{ scale: 1.05 }}
              whileTap={{ scale: 0.95 }}
              onClick={() => navigate(-1)}
              className="flex items-center gap-2 text-purple-600 hover:text-purple-800 font-bold text-lg"
            >
              <ArrowLeft className="w-6 h-6" />
              Kthehu
            </motion.button>
            
            <div className="flex items-center gap-4">
              <motion.div 
                animate={{ rotate: [0, 10, -10, 0] }}
                transition={{ duration: 2, repeat: Infinity }}
                className="flex items-center gap-2 bg-gradient-to-r from-yellow-400 to-orange-500 text-white px-4 py-2 rounded-full font-bold shadow-lg"
              >
                <span className="text-2xl">🪙</span>
                <span className="text-xl">{coins}</span>
              </motion.div>
              
              <motion.div 
                animate={{ scale: [1, 1.1, 1] }}
                transition={{ duration: 1.5, repeat: Infinity }}
                className="flex items-center gap-2 bg-gradient-to-r from-blue-500 to-purple-600 text-white px-4 py-2 rounded-full font-bold shadow-lg"
              >
                <Star className="w-5 h-5 fill-white" />
                <span className="text-xl">{score}</span>
              </motion.div>
            </div>
          </div>

          {/* Fun Progress Bar */}
          <div className="relative h-8 bg-gray-200 rounded-full overflow-hidden shadow-inner">
            <motion.div
              initial={{ width: 0 }}
              animate={{ width: `${((currentSlide + 1) / lesson.slides.length) * 100}%` }}
              className="h-full bg-gradient-to-r from-green-400 via-blue-500 to-purple-600 flex items-center justify-end pr-2"
              transition={{ duration: 0.5 }}
            >
              <motion.span
                animate={{ rotate: 360 }}
                transition={{ duration: 2, repeat: Infinity, ease: "linear" }}
                className="text-white text-xl"
              >
                🚀
              </motion.span>
            </motion.div>
            <div className="absolute inset-0 flex items-center justify-center font-bold text-white text-shadow">
              {currentSlide + 1} / {lesson.slides.length}
            </div>
          </div>
        </div>
      </motion.div>

      <div className="container mx-auto px-4 py-8">
        <div className="max-w-5xl mx-auto">
          <div className="grid grid-cols-1 lg:grid-cols-4 gap-6">
            {/* Animated Slide Navigation */}
            <motion.div
              initial={{ x: -100, opacity: 0 }}
              animate={{ x: 0, opacity: 1 }}
              className="lg:col-span-1"
            >
              <div className="bg-white rounded-2xl shadow-xl p-4 sticky top-24">
                <h3 className="text-lg font-bold mb-4 text-purple-600 flex items-center gap-2">
                  <BookOpen className="w-5 h-5" />
                  Slides
                </h3>
                <div className="space-y-2 max-h-96 overflow-y-auto">
                  {lesson.slides.map((s, idx) => {
                    const sType = s.slide_type || s.type;
                    return (
                      <motion.button
                        key={idx}
                        whileHover={{ scale: 1.05, x: 5 }}
                        whileTap={{ scale: 0.95 }}
                        onClick={() => goToSlide(idx)}
                        disabled={idx > currentSlide}
                        className={`w-full text-left p-3 rounded-xl transition-all ${
                          idx === currentSlide
                            ? 'bg-gradient-to-r from-purple-500 to-pink-500 text-white shadow-lg scale-105'
                            : idx < currentSlide
                            ? 'bg-green-100 text-green-800 hover:bg-green-200'
                            : 'bg-gray-100 text-gray-400 cursor-not-allowed'
                        }`}
                      >
                        <div className="flex items-center gap-2">
                          <span className="text-2xl">
                            {sType === 'question' ? '❓' : 
                             sType === 'teaching' ? '📖' : 
                             sType === 'practice' ? '✏️' : '📝'}
                          </span>
                          <span className="text-sm font-medium truncate">
                            Slide {idx + 1}
                          </span>
                          {idx < currentSlide && (
                            <Check className="w-4 h-4 ml-auto" />
                          )}
                        </div>
                      </motion.button>
                    );
                  })}
                </div>
              </div>
            </motion.div>

            {/* Main Content Area */}
            <div className="lg:col-span-3">
              <AnimatePresence mode="wait">
                <motion.div
                  key={currentSlide}
                  initial={{ opacity: 0, x: 100, rotateY: 90 }}
                  animate={{ opacity: 1, x: 0, rotateY: 0 }}
                  exit={{ opacity: 0, x: -100, rotateY: -90 }}
                  transition={{ duration: 0.5 }}
                  className="bg-white rounded-3xl shadow-2xl p-8 border-4 border-purple-200"
                >
                  {/* Slide Title with Animation */}
                  <motion.div
                    initial={{ y: -20, opacity: 0 }}
                    animate={{ y: 0, opacity: 1 }}
                    transition={{ delay: 0.2 }}
                    className="mb-6"
                  >
                    <div className="flex items-center gap-3 mb-4">
                      <motion.div
                        animate={{ rotate: [0, 10, -10, 0] }}
                        transition={{ duration: 2, repeat: Infinity }}
                        className="text-5xl"
                      >
                        {slideType === 'question' ? '🤔' : 
                         slideType === 'teaching' ? '📚' : 
                         slideType === 'practice' ? '✍️' : '📖'}
                      </motion.div>
                      <h2 className="text-3xl font-bold text-transparent bg-clip-text bg-gradient-to-r from-purple-600 to-pink-600">
                        {language === 'sq' ? slide.title_sq : slide.title_en}
                      </h2>
                    </div>
                  </motion.div>

                  {/* Teaching Content */}
                  {(slideType === 'teaching' || slideType === 'example' || slideType === 'summary') && (
                    <motion.div
                      initial={{ y: 20, opacity: 0 }}
                      animate={{ y: 0, opacity: 1 }}
                      transition={{ delay: 0.3 }}
                      className="prose max-w-none"
                    >
                      <div className="bg-gradient-to-r from-blue-50 to-purple-50 p-6 rounded-2xl border-2 border-blue-200">
                        <p className="text-xl leading-relaxed text-gray-800">
                          {language === 'sq' ? slide.content_sq : slide.content_en}
                        </p>
                      </div>
                    </motion.div>
                  )}

                  {/* Question Section */}
                  {((slideType === 'question') || (slideType === 'practice')) && (
                    <motion.div
                      initial={{ y: 20, opacity: 0 }}
                      animate={{ y: 0, opacity: 1 }}
                      transition={{ delay: 0.3 }}
                      className="mt-6"
                    >
                      <div className="bg-gradient-to-br from-yellow-50 to-orange-50 p-6 rounded-2xl border-3 border-yellow-300 mb-6">
                        <h3 className="text-2xl font-bold mb-4 text-orange-800 flex items-center gap-2">
                          <Sparkles className="w-6 h-6" />
                          {language === 'sq' ? slide.question_sq : slide.question_en}
                        </h3>

                        {/* Multiple Choice */}
                        {slide.question_type === 'multiple_choice' && slide.options && (
                          <div className="space-y-3">
                            {slide.options.map((option, idx) => {
                              const isSelected = answers[`slide_${currentSlide}`] === option;
                              const isCorrectOption = option === slide.correct_answer;
                              
                              return (
                                <motion.button
                                  key={idx}
                                  whileHover={{ scale: showFeedback ? 1 : 1.02, x: showFeedback ? 0 : 5 }}
                                  whileTap={{ scale: showFeedback ? 1 : 0.98 }}
                                  onClick={() => !showFeedback && handleAnswer(option)}
                                  disabled={showFeedback}
                                  className={`w-full text-left p-5 rounded-xl border-3 transition-all font-bold text-lg ${
                                    showFeedback
                                      ? isCorrectOption
                                        ? 'bg-gradient-to-r from-green-400 to-emerald-500 border-green-600 text-white shadow-lg scale-105'
                                        : isSelected
                                        ? 'bg-gradient-to-r from-red-400 to-pink-500 border-red-600 text-white'
                                        : 'bg-gray-100 border-gray-300 text-gray-500'
                                      : 'bg-white border-purple-300 hover:border-purple-500 hover:bg-purple-50 hover:shadow-lg cursor-pointer'
                                  }`}
                                >
                                  <div className="flex items-center gap-3">
                                    <span className="text-3xl">
                                      {showFeedback && isCorrectOption ? '✅' : 
                                       showFeedback && isSelected ? '❌' : 
                                       ['🅰️', '🅱️', '©️', '🅓'][idx]}
                                    </span>
                                    <span>{option}</span>
                                  </div>
                                </motion.button>
                              );
                            })}
                          </div>
                        )}

                        {/* Fill in the Blank */}
                        {slide.question_type === 'fill_blank' && (
                          <div className="space-y-4">
                            {!showFeedback ? (
                              <div className="flex flex-col gap-4">
                                {/* Use textarea for creative/long answers (3+ sentences or mentions story), input for short answers */}
                                {(slide.question_sq && (
                                  slide.question_sq.toLowerCase().includes('tregim') || 
                                  slide.question_sq.includes('3 fjali') || 
                                  slide.question_sq.includes('5 fjali') ||
                                  slide.question_sq.includes('fjalë') ||
                                  slide.title_sq?.includes('Krijues') ||
                                  slide.title_sq?.includes('Praktikë') ||
                                  slide.question_sq.length > 80
                                )) ? (
                                  <textarea
                                    id="answer-input"
                                    rows="6"
                                    placeholder="✏️ Shkruaj përgjigjen këtu..."
                                    className="w-full p-6 border-4 border-purple-400 rounded-2xl text-lg focus:outline-none focus:border-purple-600 focus:ring-4 focus:ring-purple-200 bg-white shadow-lg resize-y"
                                    autoFocus
                                  />
                                ) : (
                                  <input
                                    id="answer-input"
                                    type="text"
                                    placeholder="✏️ Shkruaj përgjigjen këtu..."
                                    className="w-full p-6 border-4 border-purple-400 rounded-2xl text-2xl font-bold text-center focus:outline-none focus:border-purple-600 focus:ring-4 focus:ring-purple-200 bg-white shadow-lg"
                                    autoFocus
                                    onKeyPress={(e) => {
                                      if (e.key === 'Enter') {
                                        handleAnswer(e.target.value);
                                      }
                                    }}
                                  />
                                )}
                                <motion.button
                                  whileHover={{ scale: 1.05 }}
                                  whileTap={{ scale: 0.95 }}
                                  onClick={(e) => {
                                    const input = document.getElementById('answer-input');
                                    if (input && input.value.trim()) {
                                      handleAnswer(input.value);
                                    }
                                  }}
                                  className="w-full px-8 py-6 bg-gradient-to-r from-purple-500 to-pink-500 text-white rounded-2xl font-bold text-2xl hover:shadow-2xl flex items-center justify-center gap-3"
                                >
                                  <Check className="w-8 h-8" />
                                  Kontrollo Përgjigjen
                                </motion.button>
                              </div>
                            ) : (
                              <div className="p-6 bg-white rounded-2xl border-4 border-purple-300 text-center">
                                <p className="text-2xl font-bold text-gray-700">
                                  Përgjigja juaj: <span className="text-purple-600">{answers[`slide_${currentSlide}`]}</span>
                                </p>
                              </div>
                            )}
                          </div>
                        )}

                        {/* True/False */}
                        {slide.question_type === 'true_false' && (
                          <div className="flex gap-4">
                            <motion.button
                              whileHover={{ scale: showFeedback ? 1 : 1.05 }}
                              whileTap={{ scale: showFeedback ? 1 : 0.95 }}
                              onClick={() => !showFeedback && handleAnswer(true)}
                              disabled={showFeedback}
                              className={`flex-1 p-6 rounded-xl border-3 font-bold text-xl ${
                                showFeedback && slide.correct_answer === true
                                  ? 'bg-gradient-to-r from-green-400 to-emerald-500 border-green-600 text-white'
                                  : showFeedback && answers[`slide_${currentSlide}`] === true
                                  ? 'bg-gradient-to-r from-red-400 to-pink-500 border-red-600 text-white'
                                  : 'bg-white border-green-400 hover:bg-green-50 cursor-pointer'
                              }`}
                            >
                              <div className="text-center">
                                <div className="text-4xl mb-2">✅</div>
                                <div>E Vërtetë</div>
                              </div>
                            </motion.button>
                            
                            <motion.button
                              whileHover={{ scale: showFeedback ? 1 : 1.05 }}
                              whileTap={{ scale: showFeedback ? 1 : 0.95 }}
                              onClick={() => !showFeedback && handleAnswer(false)}
                              disabled={showFeedback}
                              className={`flex-1 p-6 rounded-xl border-3 font-bold text-xl ${
                                showFeedback && slide.correct_answer === false
                                  ? 'bg-gradient-to-r from-green-400 to-emerald-500 border-green-600 text-white'
                                  : showFeedback && answers[`slide_${currentSlide}`] === false
                                  ? 'bg-gradient-to-r from-red-400 to-pink-500 border-red-600 text-white'
                                  : 'bg-white border-red-400 hover:bg-red-50 cursor-pointer'
                              }`}
                            >
                              <div className="text-center">
                                <div className="text-4xl mb-2">❌</div>
                                <div>E Gabuar</div>
                              </div>
                            </motion.button>
                          </div>
                        )}
                      </div>

                      {/* Feedback with Animation */}
                      <AnimatePresence>
                        {showFeedback && slide.hasOwnProperty('correct_answer') && slide.correct_answer !== null && slide.correct_answer !== undefined && slide.correct_answer !== '' && (
                          <motion.div
                            initial={{ scale: 0, rotateZ: -10 }}
                            animate={{ scale: 1, rotateZ: 0 }}
                            exit={{ scale: 0, rotateZ: 10 }}
                            transition={{ type: "spring", stiffness: 200 }}
                            className={`p-6 rounded-2xl border-3 ${
                              isCorrect
                                ? 'bg-gradient-to-r from-green-100 to-emerald-100 border-green-400'
                                : 'bg-gradient-to-r from-red-100 to-pink-100 border-red-400'
                            }`}
                          >
                            <div className="flex items-center gap-3 mb-3">
                              <span className="text-5xl">
                                {isCorrect ? '🎉' : '💪'}
                              </span>
                              <div>
                                <h4 className={`text-2xl font-bold ${
                                  isCorrect ? 'text-green-800' : 'text-red-800'
                                }`}>
                                  {isCorrect ? 'Shumë mirë! 🌟' : 'Provo përsëri! 💡'}
                                </h4>
                                {slide.explanation_sq && (
                                  <p className="text-lg text-gray-700 mt-2">
                                    {slide.explanation_sq}
                                  </p>
                                )}
                              </div>
                            </div>
                          </motion.div>
                        )}
                      </AnimatePresence>
                    </motion.div>
                  )}

                  {/* Navigation Button */}
                  <div className="mt-8 flex justify-center">
                    {/* Always show next button */}
                    <motion.button
                        whileHover={{ scale: 1.05 }}
                        whileTap={{ scale: 0.95 }}
                        onClick={handleNext}
                        className="px-12 py-5 bg-gradient-to-r from-purple-500 via-pink-500 to-red-500 text-white rounded-2xl hover:shadow-2xl font-bold text-2xl transform transition-all flex items-center gap-3"
                      >
                        {currentSlide === lesson.slides.length - 1 ? (
                          <>
                            <Trophy className="w-8 h-8" />
                            Përfundo Mësimin
                            <Sparkles className="w-8 h-8" />
                          </>
                        ) : (
                          <>
                            Vazhdo
                            <ArrowRight className="w-8 h-8 animate-bounce" />
                          </>
                        )}
                      </motion.button>
                  </div>
                </motion.div>
              </AnimatePresence>
            </div>
          </div>
        </div>
      </div>
    </div>
  );
};

export default InteractiveLessonViewer;
