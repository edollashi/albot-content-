import React, { useState, useEffect } from 'react';
import { useParams, useNavigate } from 'react-router-dom';
import { toast } from 'sonner';

const BACKEND_URL = process.env.REACT_APP_BACKEND_URL || import.meta.env.REACT_APP_BACKEND_URL;

/**
 * Enhanced Lesson Viewer - MyMaths + Atom Learning Fusion
 * Features:
 * - Visual animations (CPA approach)
 * - Interactive questions (drag-drop, fill-blanks, games)
 * - Immediate feedback with explanations
 * - Progress tracking (Atom style)
 * - Gamification (coins, time bonuses)
 */
const EnhancedLessonViewer = () => {
  const { lessonId } = useParams();
  const navigate = useNavigate();
  
  const [lesson, setLesson] = useState(null);
  const [progress, setProgress] = useState(null);
  const [loading, setLoading] = useState(true);
  
  // Current state
  const [currentPhase, setCurrentPhase] = useState('teaching'); // 'teaching', 'practice', 'game'
  const [currentSlideIndex, setCurrentSlideIndex] = useState(0);
  const [currentSlide, setCurrentSlide] = useState(null);
  
  // Question state
  const [userAnswer, setUserAnswer] = useState('');
  const [selectedOption, setSelectedOption] = useState(null);
  const [showFeedback, setShowFeedback] = useState(false);
  const [isCorrect, setIsCorrect] = useState(false);
  const [hintsUsed, setHintsUsed] = useState(0);
  const [slideStartTime, setSlideStartTime] = useState(Date.now());
  
  // Drag and drop state
  const [draggedItem, setDraggedItem] = useState(null);
  const [dropZoneAnswers, setDropZoneAnswers] = useState({});
  
  const userId = localStorage.getItem('userId') || 'demo-student-1';

  // Fetch lesson data
  useEffect(() => {
    fetchLesson();
    fetchProgress();
  }, [lessonId]);

  // Update current slide when phase or index changes
  useEffect(() => {
    if (lesson) {
      updateCurrentSlide();
    }
  }, [lesson, currentPhase, currentSlideIndex]);

  const fetchLesson = async () => {
    try {
      const response = await fetch(`${BACKEND_URL}/api/school/enhanced-lessons/${lessonId}`);
      if (!response.ok) throw new Error('Failed to fetch lesson');
      
      const data = await response.json();
      setLesson(data);
    } catch (error) {
      console.error('Error fetching lesson:', error);
      toast.error('Gabim në ngarkimin e mësimit');
    } finally {
      setLoading(false);
    }
  };

  const fetchProgress = async () => {
    try {
      const response = await fetch(`${BACKEND_URL}/api/school/enhanced-lessons/progress/${userId}/${lessonId}`);
      if (!response.ok) throw new Error('Failed to fetch progress');
      
      const data = await response.json();
      setProgress(data);
      
      // Resume from where user left off
      if (data.current_phase && data.current_slide) {
        setCurrentPhase(data.current_phase);
        const slideNum = data.current_slide - 1; // Convert to 0-indexed
        setCurrentSlideIndex(slideNum);
      }
    } catch (error) {
      console.error('Error fetching progress:', error);
    }
  };

  const updateCurrentSlide = () => {
    if (!lesson) return;
    
    let slides = [];
    if (currentPhase === 'teaching') {
      slides = lesson.teaching_slides || [];
    } else if (currentPhase === 'practice') {
      slides = lesson.practice_slides || [];
    } else if (currentPhase === 'game') {
      slides = lesson.game_slides || [];
    }
    
    if (slides.length > 0 && currentSlideIndex < slides.length) {
      setCurrentSlide(slides[currentSlideIndex]);
      setSlideStartTime(Date.now());
      resetQuestionState();
    } else {
      setCurrentSlide(null);
    }
  };

  const resetQuestionState = () => {
    setUserAnswer('');
    setSelectedOption(null);
    setShowFeedback(false);
    setIsCorrect(false);
    setHintsUsed(0);
    setDropZoneAnswers({});
  };

  const handleNext = async () => {
    // Save progress for current slide
    await saveSlideProgress();
    
    let slides = getCurrentSlides();
    
    if (currentSlideIndex < slides.length - 1) {
      // Move to next slide in current phase
      setCurrentSlideIndex(currentSlideIndex + 1);
    } else {
      // Move to next phase or complete
      if (currentPhase === 'teaching') {
        setCurrentPhase('practice');
        setCurrentSlideIndex(0);
        toast.success('Shk question, tani provoje vetë!');
      } else if (currentPhase === 'practice') {
        setCurrentPhase('game');
        setCurrentSlideIndex(0);
        toast.success('Luaj dhe mëso! 🎮');
      } else {
        // Complete lesson
        await completeLesson();
      }
    }
  };

  const getCurrentSlides = () => {
    if (!lesson) return [];
    if (currentPhase === 'teaching') return lesson.teaching_slides || [];
    if (currentPhase === 'practice') return lesson.practice_slides || [];
    if (currentPhase === 'game') return lesson.game_slides || [];
    return [];
  };

  const saveSlideProgress = async () => {
    if (!currentSlide) return;
    
    const timeSpent = Math.floor((Date.now() - slideStartTime) / 1000);
    
    const slideProgress = {
      slide_number: currentSlide.slide_number,
      completed: true,
      attempts: 1,
      correct: isCorrect,
      time_spent: timeSpent,
      answer_given: userAnswer || selectedOption,
      hints_used: hintsUsed
    };
    
    try {
      await fetch(`${BACKEND_URL}/api/school/enhanced-lessons/progress/${userId}/${lessonId}/update`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({
          current_slide: currentSlideIndex + 1,
          current_phase: currentPhase,
          slide_progress: slideProgress
        })
      });
    } catch (error) {
      console.error('Error saving progress:', error);
    }
  };

  const completeLesson = async () => {
    try {
      const response = await fetch(`${BACKEND_URL}/api/school/enhanced-lessons/progress/${userId}/${lessonId}/complete`, {
        method: 'POST'
      });
      
      if (!response.ok) throw new Error('Failed to complete lesson');
      
      const data = await response.json();
      
      toast.success(
        data.mastery_achieved 
          ? `🎉 Përgëzime! Fitove ${data.coins_earned} monedha!` 
          : `Mirë! Fitove ${data.coins_earned} monedha. Provo përsëri për më shumë!`
      );
      
      setTimeout(() => {
        navigate('/lessons');
      }, 2000);
    } catch (error) {
      console.error('Error completing lesson:', error);
      toast.error('Gabim në përfundimin e mësimit');
    }
  };

  const checkAnswer = () => {
    if (!currentSlide) return;
    
    let correct = false;
    
    if (currentSlide.question_type === 'multiple_choice') {
      correct = selectedOption === currentSlide.correct_answer;
    } else if (currentSlide.question_type === 'fill_blank') {
      correct = userAnswer.trim().toLowerCase() === currentSlide.correct_answer.trim().toLowerCase();
    } else if (currentSlide.question_type === 'drag_drop') {
      const correctAnswers = JSON.parse(currentSlide.correct_answer);
      correct = JSON.stringify(dropZoneAnswers) === JSON.stringify(correctAnswers);
    }
    
    setIsCorrect(correct);
    setShowFeedback(true);
    
    if (correct) {
      toast.success('Saktë! ✅');
    } else {
      toast.error('Provo përsëri! ❌');
    }
  };

  const showHint = () => {
    if (!currentSlide || !currentSlide.hints || currentSlide.hints.length === 0) return;
    
    if (hintsUsed < currentSlide.hints.length) {
      toast.info(currentSlide.hints[hintsUsed]);
      setHintsUsed(hintsUsed + 1);
    } else {
      toast.info('Nuk ka më këshilla!');
    }
  };

  // Drag and drop handlers
  const handleDragStart = (item) => {
    setDraggedItem(item);
  };

  const handleDrop = (zoneId) => {
    if (draggedItem) {
      setDropZoneAnswers({
        ...dropZoneAnswers,
        [zoneId]: draggedItem.id
      });
      setDraggedItem(null);
    }
  };

  if (loading) {
    return (
      <div className="min-h-screen flex items-center justify-center bg-gradient-to-br from-teal-50 to-blue-50">
        <div className="text-center">
          <div className="animate-spin rounded-full h-16 w-16 border-b-4 border-teal-500 mx-auto"></div>
          <p className="mt-4 text-gray-600">Duke ngarkuar mësimin...</p>
        </div>
      </div>
    );
  }

  if (!lesson || !currentSlide) {
    return (
      <div className="min-h-screen flex items-center justify-center">
        <div className="text-center">
          <p className="text-xl text-gray-600">Mësimi nuk u gjet</p>
          <button
            onClick={() => navigate('/lessons')}
            className="mt-4 px-6 py-2 bg-teal-500 text-white rounded-lg hover:bg-teal-600"
          >
            Kthehu tek Mësimet
          </button>
        </div>
      </div>
    );
  }

  return (
    <div className="min-h-screen bg-gradient-to-br from-teal-50 via-blue-50 to-purple-50">
      {/* Header */}
      <div className="bg-white shadow-md">
        <div className="max-w-7xl mx-auto px-4 py-4">
          <div className="flex items-center justify-between">
            <button
              onClick={() => navigate('/lessons')}
              className="flex items-center text-gray-600 hover:text-gray-900"
            >
              <svg className="w-6 h-6 mr-2" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M15 19l-7-7 7-7" />
              </svg>
              Prapa
            </button>
            
            <div className="text-center flex-1">
              <h1 className="text-2xl font-bold text-gray-900">{lesson.title_sq}</h1>
              <p className="text-sm text-gray-500 mt-1">
                {currentPhase === 'teaching' && '📖 Mësimi'}
                {currentPhase === 'practice' && '✏️ Praktikë'}
                {currentPhase === 'game' && '🎮 Lojë'}
              </p>
            </div>
            
            <div className="text-right">
              <p className="text-sm text-gray-600">
                Slide {currentSlideIndex + 1} / {getCurrentSlides().length}
              </p>
            </div>
          </div>
        </div>
      </div>

      {/* Progress Bar */}
      <div className="max-w-7xl mx-auto px-4 mt-2">
        <div className="w-full bg-gray-200 rounded-full h-2">
          <div
            className="bg-gradient-to-r from-teal-500 to-blue-500 h-2 rounded-full transition-all duration-300"
            style={{
              width: `${((currentSlideIndex + 1) / getCurrentSlides().length) * 100}%`
            }}
          ></div>
        </div>
      </div>

      {/* Main Content */}
      <div className="max-w-5xl mx-auto px-4 py-8">
        <div className="bg-white rounded-2xl shadow-xl p-8">
          {/* TEACHING SLIDE */}
          {currentPhase === 'teaching' && currentSlide && (
            <div className="space-y-6">
              <h2 className="text-3xl font-bold text-gray-900">{currentSlide.title_sq}</h2>
              
              <div className="text-lg text-gray-700 leading-relaxed">
                {currentSlide.content_sq}
              </div>
              
              {/* Steps */}
              {currentSlide.steps && currentSlide.steps.length > 0 && (
                <div className="bg-teal-50 rounded-xl p-6 space-y-3">
                  <h3 className="font-semibold text-teal-900">Hapat:</h3>
                  {currentSlide.steps.map((step, index) => (
                    <div key={index} className="flex items-start">
                      <span className="flex-shrink-0 w-8 h-8 bg-teal-500 text-white rounded-full flex items-center justify-center font-bold mr-3">
                        {index + 1}
                      </span>
                      <p className="text-gray-700 mt-1">{step.step_sq}</p>
                    </div>
                  ))}
                </div>
              )}
              
              {/* Examples */}
              {currentSlide.examples && currentSlide.examples.length > 0 && (
                <div className="bg-blue-50 rounded-xl p-6">
                  <h3 className="font-semibold text-blue-900 mb-3">Shembuj:</h3>
                  {currentSlide.examples.map((example, index) => (
                    <div key={index} className="mb-4">
                      <p className="font-medium text-gray-900">{example.problem}</p>
                      {example.solution_steps && (
                        <div className="mt-2 space-y-1">
                          {example.solution_steps.map((step, stepIndex) => (
                            <p key={stepIndex} className="text-gray-700 ml-4">→ {step}</p>
                          ))}
                        </div>
                      )}
                    </div>
                  ))}
                </div>
              )}
              
              <button
                onClick={handleNext}
                className="w-full mt-6 py-4 bg-gradient-to-r from-teal-500 to-blue-500 text-white text-lg font-semibold rounded-xl hover:from-teal-600 hover:to-blue-600 transition-all shadow-lg"
              >
                Vazhdo →
              </button>
            </div>
          )}

          {/* PRACTICE SLIDE (Questions) */}
          {currentPhase === 'practice' && currentSlide && (
            <div className="space-y-6">
              <h2 className="text-2xl font-bold text-gray-900">{currentSlide.question_sq}</h2>
              
              {/* Multiple Choice */}
              {currentSlide.question_type === 'multiple_choice' && (
                <div className="space-y-3">
                  {currentSlide.options.map((option) => (
                    <button
                      key={option.id}
                      onClick={() => setSelectedOption(option.id)}
                      className={`w-full p-4 rounded-xl border-2 text-left transition-all ${
                        selectedOption === option.id
                          ? 'border-teal-500 bg-teal-50'
                          : 'border-gray-200 hover:border-teal-300'
                      } ${
                        showFeedback && option.id === currentSlide.correct_answer
                          ? 'border-green-500 bg-green-50'
                          : ''
                      } ${
                        showFeedback && selectedOption === option.id && !isCorrect
                          ? 'border-red-500 bg-red-50'
                          : ''
                      }`}
                      disabled={showFeedback}
                    >
                      <span className="font-semibold mr-3">{option.id}.</span>
                      {option.text}
                    </button>
                  ))}
                </div>
              )}
              
              {/* Fill in the Blank */}
              {currentSlide.question_type === 'fill_blank' && (
                <div>
                  <input
                    type="text"
                    value={userAnswer}
                    onChange={(e) => setUserAnswer(e.target.value)}
                    className="w-full p-4 border-2 border-gray-300 rounded-xl text-lg focus:border-teal-500 focus:outline-none"
                    placeholder="Shkruaj përgjigjen..."
                    disabled={showFeedback}
                  />
                </div>
              )}
              
              {/* Drag and Drop */}
              {currentSlide.question_type === 'drag_drop' && currentSlide.interactive_element && (
                <div className="space-y-6">
                  {/* Draggable Items */}
                  <div className="flex flex-wrap gap-3 p-4 bg-gray-50 rounded-xl">
                    {currentSlide.interactive_element.draggable_items.map((item) => (
                      <div
                        key={item.id}
                        draggable
                        onDragStart={() => handleDragStart(item)}
                        className="px-6 py-3 bg-white border-2 border-teal-500 rounded-lg cursor-move hover:shadow-lg transition-all"
                      >
                        {item.content}
                      </div>
                    ))}
                  </div>
                  
                  {/* Drop Zones */}
                  <div className="space-y-3">
                    {currentSlide.interactive_element.drop_zones.map((zone) => (
                      <div
                        key={zone.id}
                        onDragOver={(e) => e.preventDefault()}
                        onDrop={() => handleDrop(zone.id)}
                        className="p-4 border-2 border-dashed border-gray-300 rounded-xl min-h-[60px] flex items-center justify-between hover:border-teal-400 transition-all"
                      >
                        <span className="text-gray-700">{zone.label}</span>
                        {dropZoneAnswers[zone.id] && (
                          <span className="px-4 py-2 bg-teal-100 text-teal-900 rounded-lg font-semibold">
                            {currentSlide.interactive_element.draggable_items.find(i => i.id === dropZoneAnswers[zone.id])?.content}
                          </span>
                        )}
                      </div>
                    ))}
                  </div>
                </div>
              )}
              
              {/* Feedback */}
              {showFeedback && (
                <div className={`p-4 rounded-xl ${isCorrect ? 'bg-green-50 border-2 border-green-500' : 'bg-red-50 border-2 border-red-500'}`}>
                  <p className={`font-semibold ${isCorrect ? 'text-green-900' : 'text-red-900'}`}>
                    {isCorrect ? currentSlide.feedback_correct_sq : currentSlide.feedback_incorrect_sq}
                  </p>
                  {currentSlide.explanation_sq && (
                    <p className="mt-2 text-gray-700">{currentSlide.explanation_sq}</p>
                  )}
                </div>
              )}
              
              {/* Action Buttons */}
              <div className="flex gap-3">
                {!showFeedback && currentSlide.hints && currentSlide.hints.length > 0 && (
                  <button
                    onClick={showHint}
                    className="px-6 py-3 bg-yellow-100 text-yellow-900 rounded-xl hover:bg-yellow-200 transition-all"
                  >
                    💡 Këshillë
                  </button>
                )}
                
                {!showFeedback ? (
                  <button
                    onClick={checkAnswer}
                    className="flex-1 py-3 bg-gradient-to-r from-teal-500 to-blue-500 text-white font-semibold rounded-xl hover:from-teal-600 hover:to-blue-600 transition-all shadow-lg"
                  >
                    Kontrollo Përgjigjen
                  </button>
                ) : (
                  <button
                    onClick={handleNext}
                    className="flex-1 py-3 bg-gradient-to-r from-teal-500 to-blue-500 text-white font-semibold rounded-xl hover:from-teal-600 hover:to-blue-600 transition-all shadow-lg"
                  >
                    {isCorrect ? 'Vazhdo →' : 'Provo Përsëri'}
                  </button>
                )}
              </div>
            </div>
          )}

          {/* GAME SLIDE */}
          {currentPhase === 'game' && currentSlide && (
            <div className="text-center space-y-6">
              <div className="mb-6">
                <h2 className="text-3xl font-bold text-transparent bg-clip-text bg-gradient-to-r from-purple-600 to-pink-600">
                  {currentSlide.title_sq}
                </h2>
                <p className="text-gray-600 mt-2">{currentSlide.instructions_sq}</p>
              </div>
              
              {/* Game theme background */}
              <div className="relative h-64 bg-gradient-to-b from-blue-400 to-purple-500 rounded-2xl overflow-hidden">
                <div className="absolute inset-0 flex items-center justify-center">
                  <span className="text-6xl animate-bounce">🎮</span>
                </div>
              </div>
              
              <button
                onClick={handleNext}
                className="w-full py-4 bg-gradient-to-r from-purple-500 to-pink-500 text-white text-lg font-semibold rounded-xl hover:from-purple-600 hover:to-pink-600 transition-all shadow-lg"
              >
                Fillo Lojën! 🚀
              </button>
            </div>
          )}
        </div>
      </div>
    </div>
  );
};

export default EnhancedLessonViewer;
