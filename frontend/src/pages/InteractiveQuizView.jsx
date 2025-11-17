import { useState, useEffect } from "react";
import { useParams, useNavigate } from "react-router-dom";
import axios from "axios";
import { API } from "../App";
import { Button } from "../components/ui/button";
import { Card, CardContent, CardHeader, CardTitle } from "../components/ui/card";
import { CheckCircle, XCircle, Star, Trophy, Coins, ArrowLeft, Home, Sparkles, Award, Target, BarChart3 } from "lucide-react";
import Confetti from 'react-confetti';
import BackgroundMusicPlayer from '../components/BackgroundMusicPlayer';
import '../styles/quiz-animations.css';

/**
 * Interactive Quiz Component for Young Children (Ages 3-10)
 * Features: Visual elements, emoji, animations, rewards
 */
export default function InteractiveQuizView() {
  const { quizId } = useParams();
  const navigate = useNavigate();
  const searchParams = new URLSearchParams(window.location.search);
  const userId = searchParams.get('userId') || localStorage.getItem('userId');
  
  const [quiz, setQuiz] = useState(null);
  const [loading, setLoading] = useState(true);
  const [currentQuestion, setCurrentQuestion] = useState(0);
  const [selectedAnswer, setSelectedAnswer] = useState(null);
  const [showFeedback, setShowFeedback] = useState(false);
  const [score, setScore] = useState(0);
  const [coins, setCoins] = useState(0);
  const [confetti, setConfetti] = useState(false);
  const [quizCompleted, setQuizCompleted] = useState(false);
  const [userAnswers, setUserAnswers] = useState([]);

  useEffect(() => {
    loadQuiz();
  }, [quizId]);

  const loadQuiz = async () => {
    try {
      const response = await axios.get(`${API}/quizzes/${quizId}`);
      setQuiz(response.data);
      // Initialize userAnswers array with nulls
      setUserAnswers(new Array(response.data.questions.length).fill(null));
      setLoading(false);
    } catch (error) {
      console.error("Error loading quiz:", error);
      setLoading(false);
    }
  };

  const question = quiz?.questions[currentQuestion];
  const isLastQuestion = currentQuestion === quiz?.questions?.length - 1;

  // Character feedback messages
  const characterFeedback = {
    correct: [
      "🎉 Bravo! Shumë mirë!",
      "⭐ Perfekt! Vazhdo kështu!",
      "🌟 Shkëlqyer! Je hero!",
      "💪 Fantastike! Rreh të gjithë!",
      "🚀 Uau! Mendje e mprehtë!"
    ],
    incorrect: [
      "🤔 Hmm, provo përsëri!",
      "💙 Nuk ka gjë! Herën tjetër do ta marrësh!",
      "🌈 Mësojmë nga gabimet!",
      "⭐ Mund ta bësh më mirë!",
      "💪 Provo përsëri, besoj tek ti!"
    ]
  };

  const handleAnswer = (answerIndex) => {
    if (showFeedback) return;

    setSelectedAnswer(answerIndex);
    setShowFeedback(true);
    
    // Save the user's answer
    const newAnswers = [...userAnswers];
    newAnswers[currentQuestion] = answerIndex;
    setUserAnswers(newAnswers);

    const isCorrect = answerIndex === question.correct_answer;

    if (isCorrect) {
      setScore(score + 1);
      setCoins(coins + 10);
      setConfetti(true);
      
      // Play success sound (if available)
      playSound('success');
      
      setTimeout(() => setConfetti(false), 2000);
    } else {
      playSound('incorrect');
    }

    // NDRYSIM: Nuk kalon automatikisht, përdoruesi duhet të klikojë "Vazhdo"
  };

  const handleNext = async () => {
    if (isLastQuestion) {
      // Submit quiz and get results
      try {
        const answers = userAnswers.map(a => a === null ? -1 : a);
        console.log('Submitting quiz:', {user_id: userId, quiz_id: quizId, answers});
        const response = await axios.post(`${API}/quizzes/submit`, {
          user_id: userId,
          quiz_id: quizId,
          answers: answers
        });
        console.log('✅ Quiz submitted successfully:', response.data);
        
        // Store results to show in completion screen
        window.localStorage.setItem('lastQuizResult', JSON.stringify({
          score: response.data.score,
          total: response.data.total,
          percentage: response.data.percentage,
          timestamp: new Date().toISOString()
        }));
      } catch (error) {
        console.error('❌ Failed to submit quiz:', error.response?.data || error.message);
      }
      
      setQuizCompleted(true);
    } else {
      setCurrentQuestion(currentQuestion + 1);
      setSelectedAnswer(null);
      setShowFeedback(false);
    }
  };

  const playSound = (type) => {
    // Placeholder for sound effects
    // Can integrate Howler.js later
    console.log(`Playing sound: ${type}`);
  };

  const getRandomFeedback = (isCorrect) => {
    const messages = isCorrect ? characterFeedback.correct : characterFeedback.incorrect;
    return messages[Math.floor(Math.random() * messages.length)];
  };

  const getEmojiForSubject = (subject) => {
    const emojiMap = {
      'math': '🔢',
      'albanian': '📖',
      'science': '🔬',
      'culture': '🏛️',
      'technology': '💻'
    };
    return emojiMap[subject?.toLowerCase()] || '📚';
  };

  if (!quiz || loading) {
    return (
      <div className="min-h-screen bg-gradient-to-br from-purple-100 via-pink-100 to-blue-100 flex items-center justify-center">
        <div className="text-center">
          <div className="text-6xl mb-4 animate-bounce">📚</div>
          <div className="text-xl font-semibold text-gray-700">Duke ngarkuar...</div>
        </div>
      </div>
    );
  }

  // Completion Screen
  if (quizCompleted) {
    const percentage = Math.round((score / quiz.questions.length) * 100);
    const isPerfect = percentage === 100;
    const isGreat = percentage >= 80;
    const isGood = percentage >= 60;
    
    const message = isPerfect ? "🏆 PERFEKT!" : isGreat ? "🎉 Fantastike!" : isGood ? "👍 Shumë mirë!" : "💪 Vazhdo të mësosh!";
    const emoji = isPerfect ? "🏆" : isGreat ? "🎊" : isGood ? "🌟" : "💪";
    
    return (
      <div className="min-h-screen bg-gradient-to-br from-purple-100 via-pink-100 to-blue-100 p-4 flex items-center justify-center relative overflow-hidden">
        {/* Background sparkles */}
        <div className="absolute inset-0 overflow-hidden pointer-events-none">
          {[...Array(20)].map((_, i) => (
            <div 
              key={i}
              className="absolute animate-sparkle"
              style={{
                left: `${Math.random() * 100}%`,
                top: `${Math.random() * 100}%`,
                fontSize: `${20 + Math.random() * 40}px`,
                animationDelay: `${Math.random() * 2}s`
              }}
            >
              ⭐
            </div>
          ))}
        </div>

        {/* Confetti for great performance */}
        {isGreat && (
          <Confetti
            width={window.innerWidth}
            height={window.innerHeight}
            recycle={true}
            numberOfPieces={100}
            gravity={0.2}
          />
        )}

        <Card className="max-w-3xl w-full shadow-2xl animate-bounce-in relative z-10">
          <CardContent className="pt-10 pb-10 text-center">
            {/* Trophy/Star animation */}
            <div className="text-9xl mb-6 animate-float">{emoji}</div>
            
            {/* Message with gradient text */}
            <h2 className="text-5xl font-bold mb-4 gradient-text">{message}</h2>
            <p className="text-2xl text-gray-700 mb-2">Mbarove kuizin:</p>
            <p className="text-3xl font-bold text-purple-600 mb-8">{quiz.title_sq}</p>
            
            {/* Stats cards with animations */}
            <div className="grid grid-cols-1 md:grid-cols-3 gap-6 mb-8">
              <div className="bg-gradient-to-br from-yellow-50 to-yellow-100 rounded-2xl p-8 border-4 border-yellow-300 shadow-xl transform hover:scale-105 transition-all">
                <div className="text-6xl mb-3 coin-flip">🪙</div>
                <div className="text-4xl font-bold text-yellow-700">{coins}</div>
                <div className="text-base text-yellow-600 font-semibold mt-2">Monedha fituar</div>
              </div>
              
              <div className="bg-gradient-to-br from-green-50 to-green-100 rounded-2xl p-8 border-4 border-green-300 shadow-xl transform hover:scale-105 transition-all">
                <div className="text-6xl mb-3">✅</div>
                <div className="text-4xl font-bold text-green-700">{score}/{quiz.questions.length}</div>
                <div className="text-base text-green-600 font-semibold mt-2">Përgjigje të sakta</div>
              </div>
              
              <div className="bg-gradient-to-br from-purple-50 to-purple-100 rounded-2xl p-8 border-4 border-purple-300 shadow-xl transform hover:scale-105 transition-all">
                <div className="text-6xl mb-3">📊</div>
                <div className="text-4xl font-bold text-purple-700">{percentage}%</div>
                <div className="text-base text-purple-600 font-semibold mt-2">Përqindje suksesi</div>
              </div>
            </div>

            {/* Achievement badge for great performance */}
            {isGreat && (
              <div className="mb-8 p-6 bg-gradient-to-r from-amber-100 to-amber-200 rounded-2xl border-4 border-amber-400 animate-pulse-glow">
                <div className="flex items-center justify-center gap-4">
                  <Award className="w-12 h-12 text-amber-600" />
                  <div className="text-left">
                    <div className="text-2xl font-bold text-amber-800">
                      {isPerfect ? "Arritje e Përsosur! 🏆" : "Arritje e Shkëlqyer! ⭐"}
                    </div>
                    <div className="text-amber-700">
                      {isPerfect ? "100% - Ti je kampion!" : "Mbi 80% - Shumë mirë!"}
                    </div>
                  </div>
                </div>
              </div>
            )}

            {/* Action buttons */}
            <div className="flex flex-col sm:flex-row gap-4 justify-center">
              <Button 
                size="lg"
                onClick={() => {
                  // Navigate to dashboard and force reload
                  navigate(`/student/dashboard?studentId=${userId || 'student-2a-01'}&refresh=true`);
                  setTimeout(() => window.location.reload(), 100);
                }}
                className="bg-gradient-to-r from-green-500 to-emerald-600 hover:from-green-600 hover:to-emerald-700 text-white px-10 py-6 text-xl font-bold shadow-xl transform hover:scale-105 transition-all"
              >
                <BarChart3 className="w-6 h-6 mr-2" />
                Shiko Dashboard
              </Button>
              <Button 
                size="lg"
                onClick={() => navigate(-1)}
                className="bg-gradient-to-r from-blue-500 to-purple-600 hover:from-blue-600 hover:to-purple-700 text-white px-10 py-6 text-xl font-bold shadow-xl transform hover:scale-105 transition-all"
              >
                <Home className="w-6 h-6 mr-2" />
                Kuize të Tjera
              </Button>
              <Button 
                size="lg"
                variant="outline"
                onClick={() => window.location.reload()}
                className="px-10 py-6 text-xl font-bold border-2 hover:bg-gray-50 transform hover:scale-105 transition-all"
              >
                🔄 Përsërit
              </Button>
            </div>

            {/* Motivational message */}
            <p className="mt-8 text-lg text-gray-600 italic">
              {isPerfect ? "🌟 Ti je yll! Vazhdo kështu!" : 
               isGreat ? "💫 Po bën përparim të shkëlqyer!" :
               isGood ? "📈 Vazhdo të mësosh, po përmirësohesh!" :
               "💪 Mos u dorëzo! Çdo përpjekje të çon më afër suksesit!"}
            </p>
          </CardContent>
        </Card>
      </div>
    );
  }

  if (!question) {
    return <div className="text-center p-8">Loading...</div>;
  }

  return (
    <div className="min-h-screen bg-gradient-to-br from-purple-100 via-pink-100 to-blue-100 p-4">
      {confetti && (
        <>
          <Confetti
            width={window.innerWidth}
            height={window.innerHeight}
            recycle={false}
            numberOfPieces={200}
            gravity={0.3}
          />
          <div className="fixed inset-0 pointer-events-none flex items-center justify-center z-50">
            <div className="text-9xl animate-bounce">🎉</div>
          </div>
        </>
      )}

      {/* Header with progress and rewards */}
      <div className="max-w-4xl mx-auto mb-6">
        {/* Back Button */}
        <div className="mb-4">
          <Button
            variant="ghost"
            onClick={() => navigate(-1)}
            className="flex items-center gap-2 hover:bg-white/50"
          >
            <ArrowLeft className="w-5 h-5" />
            <span className="font-semibold">Kthehu Mbrapa</span>
          </Button>
        </div>

        <div className="flex justify-between items-center bg-white rounded-xl p-4 shadow-lg">
          <div className="flex items-center gap-4">
            <div className="text-3xl">{getEmojiForSubject(quiz.module_id)}</div>
            <div>
              <div className="font-bold text-gray-800">Pyetja {currentQuestion + 1}/{quiz.questions.length}</div>
              <div className="text-sm text-gray-500">Rezultati: {score}/{quiz.questions.length}</div>
            </div>
          </div>
          
          <div className="flex gap-4">
            <div className="flex items-center gap-2 bg-yellow-100 px-4 py-2 rounded-lg">
              <Coins className="w-5 h-5 text-yellow-600" />
              <span className="font-bold text-yellow-600">{coins}</span>
            </div>
            <div className="flex items-center gap-2 bg-purple-100 px-4 py-2 rounded-lg">
              <Trophy className="w-5 h-5 text-purple-600" />
              <span className="font-bold text-purple-600">{score}</span>
            </div>
          </div>
        </div>

        {/* Progress bar */}
        <div className="mt-3 bg-white rounded-full h-3 overflow-hidden shadow-inner">
          <div 
            className="h-full bg-gradient-to-r from-green-400 to-blue-500 transition-all duration-500 flex items-center justify-end pr-1"
            style={{ width: `${((currentQuestion + 1) / quiz.questions.length) * 100}%` }}
          >
            <span className="text-xs">🚀</span>
          </div>
        </div>
      </div>

      {/* Main Quiz Card */}
      <Card className="max-w-4xl mx-auto shadow-2xl">
        <CardHeader className="bg-gradient-to-r from-blue-500 to-purple-500 text-white rounded-t-xl">
          <div className="text-center">
            <div className="text-6xl mb-2">🤖</div>
            <CardTitle className="text-2xl">ALBOT</CardTitle>
            <p className="text-blue-100 mt-2">
              {showFeedback 
                ? getRandomFeedback(selectedAnswer === question.correct_answer)
                : "Lexo pyetjen me kujdes! 👇"
              }
            </p>
          </div>
        </CardHeader>

        <CardContent className="p-8">
          {/* Reading Text (if present) */}
          {(() => {
            const questionText = question.question_sq || '';
            const hasReadingText = questionText.includes('📖 LEXO TEKSTIN:');
            
            if (hasReadingText) {
              const parts = questionText.split('\n\n');
              const readingSection = parts.find(p => p.includes('📖 LEXO TEKSTIN:'));
              const actualQuestion = parts[parts.length - 1];
              
              return (
                <>
                  {/* Reading Passage */}
                  <div className="mb-8 bg-gradient-to-br from-blue-50 to-purple-50 p-6 rounded-2xl border-4 border-blue-300 shadow-lg">
                    <div className="text-center mb-4">
                      <div className="text-5xl mb-2">📖</div>
                      <h4 className="text-xl font-bold text-blue-700">Lexo Tekstin me Kujdes!</h4>
                    </div>
                    <div className="bg-white rounded-xl p-6 shadow-inner">
                      <p className="text-lg leading-relaxed text-gray-800 whitespace-pre-line">
                        {readingSection.replace('📖 LEXO TEKSTIN:', '').trim()}
                      </p>
                    </div>
                  </div>
                  
                  {/* Question */}
                  <div className="text-center mb-8">
                    <h3 className="text-2xl font-bold text-gray-800 mb-4">
                      {actualQuestion}
                    </h3>
                  </div>
                </>
              );
            }
            
            // Normal question without reading text
            return (
              <div className="text-center mb-8">
                <h3 className="text-2xl font-bold text-gray-800 mb-4">
                  {questionText}
                </h3>
              </div>
            );
          })()}

          {/* Answer Options */}
          <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
            {question.options.map((option, index) => {
              const isSelected = selectedAnswer === index;
              const isCorrect = index === question.correct_answer;
              const showResult = showFeedback && isSelected;

              let buttonClass = "h-auto py-6 text-xl font-semibold transition-all duration-300 transform";
              
              if (showResult) {
                buttonClass += isCorrect 
                  ? " bg-gradient-to-r from-green-400 to-green-600 text-white border-green-600 animate-pulse scale-105 shadow-2xl" 
                  : " bg-gradient-to-r from-red-400 to-red-600 text-white border-red-600 animate-shake";
              } else {
                buttonClass += " bg-gradient-to-br from-white to-gray-50 hover:from-blue-50 hover:to-purple-50 border-2 border-gray-300 hover:border-blue-400 hover:scale-105 hover:shadow-xl";
              }

              return (
                <Button
                  key={index}
                  onClick={() => handleAnswer(index)}
                  disabled={showFeedback}
                  className={buttonClass}
                  variant="outline"
                >
                  <div className="flex items-center gap-3 w-full justify-center">
                    <span className="text-4xl">
                      {showResult ? (isCorrect ? "✅" : "❌") : getOptionEmoji(index)}
                    </span>
                    <span>{option}</span>
                  </div>
                </Button>
              );
            })}
          </div>

          {/* Explanation (shown after answer) - Më i madh dhe më i qartë */}
          {showFeedback && (
            <div className={`mt-6 p-6 rounded-2xl shadow-lg ${
              selectedAnswer === question.correct_answer 
                ? "bg-gradient-to-br from-green-50 to-green-100 border-4 border-green-400" 
                : "bg-gradient-to-br from-blue-50 to-blue-100 border-4 border-blue-400"
            }`}>
              <div className="space-y-4">
                {/* Icon i madh */}
                <div className="text-center">
                  <div className="text-8xl mb-3 animate-pulse">
                    {selectedAnswer === question.correct_answer ? "🌟" : "🤔"}
                  </div>
                </div>
                
                {/* Titulli */}
                <div className="text-center">
                  <h4 className="text-3xl font-bold mb-2" style={{fontFamily: 'Fredoka'}}>
                    {selectedAnswer === question.correct_answer ? "SAKTË! 🎉" : "Mëso nga kjo! 💪"}
                  </h4>
                </div>

                {/* Shpjegimi me shkrim të madh */}
                <div className="bg-white rounded-xl p-6 shadow-inner">
                  <p className="text-xl leading-relaxed text-gray-800" style={{fontFamily: 'Fredoka'}}>
                    {question.explanation_sq}
                  </p>
                </div>

                {/* Butoni "Vazhdo" - Fëmija e kontrollon kur të vazhdojë */}
                <div className="text-center pt-4">
                  <Button
                    onClick={handleNext}
                    size="lg"
                    className="bg-gradient-to-r from-blue-500 to-purple-600 hover:from-blue-600 hover:to-purple-700 text-white px-12 py-6 text-2xl font-bold shadow-xl transform hover:scale-105 transition-all"
                  >
                    {isLastQuestion ? "✅ Perfundo" : "➡️ Vazhdo"}
                  </Button>
                  <p className="text-sm text-gray-500 mt-3">
                    Kliko kur të jesh gati! 👆
                  </p>
                </div>
              </div>
            </div>
          )}
        </CardContent>
      </Card>

      {/* Background Music Player */}
      {!quizCompleted && <BackgroundMusicPlayer autoPlay={false} />}
    </div>
  );
}

// Helper function to get emoji for each option
function getOptionEmoji(index) {
  const emojis = ["🅰️", "🅱️", "©️", "🅳"];
  return emojis[index] || `${index + 1}️⃣`;
}
