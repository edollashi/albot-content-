import { useState, useEffect } from 'react';
import { useNavigate } from 'react-router-dom';
import axios from 'axios';
import { Button } from '../components/ui/button';
import { Card, CardContent, CardHeader, CardTitle } from '../components/ui/card';
import { Trophy, Star, Zap, Crown, Medal, Target, ArrowLeft } from 'lucide-react';
import Confetti from 'react-confetti';

const BACKEND_URL = process.env.REACT_APP_BACKEND_URL || "https://learning-platform-23.preview.emergentagent.com";

export default function TimesTableRockStars() {
  // Get userId from localStorage or URL
  const userId = localStorage.getItem('userId') || 'student-2a-01';
  const navigate = useNavigate();
  
  // Game state
  const [gameMode, setGameMode] = useState(null); // 'practice', 'challenge', 'test'
  const [selectedTables, setSelectedTables] = useState([]);
  const [currentQuestion, setCurrentQuestion] = useState(0);
  const [questions, setQuestions] = useState([]);
  const [userAnswer, setUserAnswer] = useState('');
  const [score, setScore] = useState(0);
  const [streak, setStreak] = useState(0);
  const [timeLeft, setTimeLeft] = useState(60);
  const [gameStarted, setGameStarted] = useState(false);
  const [gameEnded, setGameEnded] = useState(false);
  const [showConfetti, setShowConfetti] = useState(false);
  const [feedback, setFeedback] = useState('');
  const [answerSubmitted, setAnswerSubmitted] = useState(false);

  // Table selection (1-12)
  const tables = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12];

  // Timer for challenge/test modes
  useEffect(() => {
    if (gameStarted && !gameEnded && (gameMode === 'challenge' || gameMode === 'test')) {
      if (timeLeft > 0) {
        const timer = setTimeout(() => setTimeLeft(timeLeft - 1), 1000);
        return () => clearTimeout(timer);
      } else {
        endGame();
      }
    }
  }, [timeLeft, gameStarted, gameEnded, gameMode]);

  const toggleTable = (table) => {
    if (selectedTables.includes(table)) {
      setSelectedTables(selectedTables.filter(t => t !== table));
    } else {
      setSelectedTables([...selectedTables, table]);
    }
  };

  const generateQuestions = () => {
    const numQuestions = gameMode === 'test' ? 25 : 10;
    const newQuestions = [];

    for (let i = 0; i < numQuestions; i++) {
      const table = selectedTables[Math.floor(Math.random() * selectedTables.length)];
      const multiplier = Math.floor(Math.random() * 12) + 1;
      newQuestions.push({
        table,
        multiplier,
        answer: table * multiplier,
        question: `${table} × ${multiplier}`
      });
    }

    return newQuestions;
  };

  const startGame = () => {
    if (selectedTables.length === 0) {
      alert('Zgjidh të paktën një tabelë!');
      return;
    }

    const newQuestions = generateQuestions();
    setQuestions(newQuestions);
    setCurrentQuestion(0);
    setScore(0);
    setStreak(0);
    setGameStarted(true);
    setGameEnded(false);
    setUserAnswer('');
    setFeedback('');
    setAnswerSubmitted(false);
    
    if (gameMode === 'challenge') {
      setTimeLeft(60); // 60 seconds
    } else if (gameMode === 'test') {
      setTimeLeft(120); // 2 minutes
    }
  };

  const submitAnswer = () => {
    const currentQ = questions[currentQuestion];
    const isCorrect = parseInt(userAnswer) === currentQ.answer;

    setAnswerSubmitted(true);

    if (isCorrect) {
      setScore(score + 1);
      setStreak(streak + 1);
      setFeedback('🎉 SAKTË!');
      
      if (streak >= 4) {
        setShowConfetti(true);
        setTimeout(() => setShowConfetti(false), 2000);
      }
    } else {
      setStreak(0);
      setFeedback(`❌ Jo mirë! Përgjigjja ishte ${currentQ.answer}`);
    }

    // Move to next question after 1.5 seconds
    setTimeout(() => {
      if (currentQuestion < questions.length - 1) {
        setCurrentQuestion(currentQuestion + 1);
        setUserAnswer('');
        setFeedback('');
        setAnswerSubmitted(false);
      } else {
        endGame();
      }
    }, 1500);
  };

  const endGame = async () => {
    setGameEnded(true);
    setGameStarted(false);

    // Calculate coins earned
    const coinsEarned = score * 5;

    // Award coins to student
    try {
      await axios.post(`${BACKEND_URL}/api/rewards/${userId}/add-coins`, {
        action: 'times_tables_game',
        score: (score / questions.length) * 100
      });
      console.log(`✅ Awarded ${coinsEarned} coins to student`);
    } catch (error) {
      console.error('Error awarding coins:', error);
    }
  };

  const handleKeyPress = (e) => {
    if (e.key === 'Enter' && !answerSubmitted) {
      submitAnswer();
    }
  };

  // Mode selection screen
  if (!gameMode) {
    return (
      <div className="min-h-screen bg-gradient-to-br from-red-100 via-orange-100 to-yellow-100 p-8">
        <div className="max-w-5xl mx-auto">
          {/* Back button */}
          <Button
            variant="ghost"
            onClick={() => navigate(-1)}
            className="mb-4 flex items-center gap-2"
          >
            <ArrowLeft className="w-5 h-5" />
            Kthehu
          </Button>

          {/* Header */}
          <div className="text-center mb-12">
            <div className="text-8xl mb-4">🎸</div>
            <h1 className="text-6xl font-bold bg-gradient-to-r from-red-600 to-orange-600 bg-clip-text text-transparent mb-4">
              Times Table Rock Stars
            </h1>
            <p className="text-xl text-gray-700">Zgjidh një mënyrë për të luajtur!</p>
          </div>

          {/* Game modes */}
          <div className="grid md:grid-cols-3 gap-6">
            {/* Practice Mode */}
            <Card className="cursor-pointer hover:shadow-2xl transition-all transform hover:scale-105"
                  onClick={() => setGameMode('practice')}>
              <CardHeader className="bg-gradient-to-br from-blue-400 to-blue-600 text-white rounded-t-xl">
                <div className="text-6xl text-center mb-2">🎯</div>
                <CardTitle className="text-2xl text-center">Stërvitje</CardTitle>
              </CardHeader>
              <CardContent className="pt-6">
                <p className="text-gray-700 text-center">
                  Mëso me qetësi pa kohë limite
                </p>
              </CardContent>
            </Card>

            {/* Challenge Mode */}
            <Card className="cursor-pointer hover:shadow-2xl transition-all transform hover:scale-105"
                  onClick={() => setGameMode('challenge')}>
              <CardHeader className="bg-gradient-to-br from-orange-400 to-red-600 text-white rounded-t-xl">
                <div className="text-6xl text-center mb-2">⚡</div>
                <CardTitle className="text-2xl text-center">Sfidë</CardTitle>
              </CardHeader>
              <CardContent className="pt-6">
                <p className="text-gray-700 text-center">
                  60 sekonda - Sa të shpejt je?
                </p>
              </CardContent>
            </Card>

            {/* Test Mode */}
            <Card className="cursor-pointer hover:shadow-2xl transition-all transform hover:scale-105"
                  onClick={() => setGameMode('test')}>
              <CardHeader className="bg-gradient-to-br from-purple-400 to-purple-600 text-white rounded-t-xl">
                <div className="text-6xl text-center mb-2">👑</div>
                <CardTitle className="text-2xl text-center">Test</CardTitle>
              </CardHeader>
              <CardContent className="pt-6">
                <p className="text-gray-700 text-center">
                  25 pyetje - A je Rock Star?
                </p>
              </CardContent>
            </Card>
          </div>
        </div>
      </div>
    );
  }

  // Table selection screen
  if (!gameStarted && !gameEnded) {
    return (
      <div className="min-h-screen bg-gradient-to-br from-red-100 via-orange-100 to-yellow-100 p-8">
        <div className="max-w-4xl mx-auto">
          {/* Back button */}
          <Button
            variant="ghost"
            onClick={() => setGameMode(null)}
            className="mb-4 flex items-center gap-2"
          >
            <ArrowLeft className="w-5 h-5" />
            Kthehu
          </Button>

          <Card className="shadow-2xl">
            <CardHeader className="bg-gradient-to-r from-red-500 to-orange-500 text-white rounded-t-xl">
              <CardTitle className="text-3xl text-center">
                🎸 Zgjidh Tabelat
              </CardTitle>
              <p className="text-center text-red-100 mt-2">
                Kliko në tabelat që dëshiron të stërvitesh
              </p>
            </CardHeader>
            <CardContent className="p-8">
              {/* Table grid */}
              <div className="grid grid-cols-4 gap-4 mb-8">
                {tables.map(table => (
                  <Button
                    key={table}
                    onClick={() => toggleTable(table)}
                    className={`h-20 text-2xl font-bold transition-all ${
                      selectedTables.includes(table)
                        ? 'bg-gradient-to-br from-orange-500 to-red-600 text-white shadow-lg scale-110'
                        : 'bg-white text-gray-700 border-2 border-gray-300 hover:border-orange-400'
                    }`}
                  >
                    {table}×
                  </Button>
                ))}
              </div>

              {/* Selected count */}
              {selectedTables.length > 0 && (
                <div className="text-center mb-6 p-4 bg-yellow-100 rounded-xl">
                  <p className="text-lg font-semibold text-gray-800">
                    ✅ {selectedTables.length} tabelë të zgjedhura: {selectedTables.sort((a, b) => a - b).map(t => `${t}×`).join(', ')}
                  </p>
                </div>
              )}

              {/* Start button */}
              <Button
                onClick={startGame}
                disabled={selectedTables.length === 0}
                size="lg"
                className="w-full py-8 text-2xl font-bold bg-gradient-to-r from-green-500 to-emerald-600 hover:from-green-600 hover:to-emerald-700 text-white shadow-xl"
              >
                🚀 Fillo Lojën!
              </Button>
            </CardContent>
          </Card>
        </div>
      </div>
    );
  }

  // Game screen
  if (gameStarted && !gameEnded) {
    const currentQ = questions[currentQuestion];
    const progress = ((currentQuestion + 1) / questions.length) * 100;

    return (
      <div className="min-h-screen bg-gradient-to-br from-red-100 via-orange-100 to-yellow-100 p-8">
        {showConfetti && (
          <Confetti
            width={window.innerWidth}
            height={window.innerHeight}
            recycle={false}
            numberOfPieces={200}
          />
        )}

        <div className="max-w-3xl mx-auto">
          {/* Stats bar */}
          <div className="bg-white rounded-xl shadow-lg p-4 mb-6 flex justify-between items-center">
            <div className="flex items-center gap-2">
              <Trophy className="w-6 h-6 text-yellow-600" />
              <span className="text-xl font-bold">{score}/{questions.length}</span>
            </div>
            
            <div className="flex items-center gap-2">
              <Zap className="w-6 h-6 text-orange-600" />
              <span className="text-xl font-bold">{streak} 🔥</span>
            </div>

            {(gameMode === 'challenge' || gameMode === 'test') && (
              <div className={`flex items-center gap-2 ${
                timeLeft < 10 ? 'text-red-600 animate-pulse' : 'text-blue-600'
              }`}>
                <Target className="w-6 h-6" />
                <span className="text-xl font-bold">{timeLeft}s</span>
              </div>
            )}
          </div>

          {/* Progress bar */}
          <div className="bg-white rounded-full h-4 mb-6 overflow-hidden shadow-inner">
            <div 
              className="h-full bg-gradient-to-r from-green-400 to-blue-500 transition-all duration-300"
              style={{ width: `${progress}%` }}
            />
          </div>

          {/* Question card */}
          <Card className="shadow-2xl">
            <CardContent className="p-12">
              <div className="text-center mb-8">
                <div className="text-xl text-gray-600 mb-4">
                  Pyetja {currentQuestion + 1} nga {questions.length}
                </div>
                <div className="text-8xl font-bold text-gray-800 mb-8">
                  {currentQ.question} = ?
                </div>
              </div>

              {/* Answer input */}
              <div className="mb-6">
                <input
                  type="number"
                  value={userAnswer}
                  onChange={(e) => setUserAnswer(e.target.value)}
                  onKeyPress={handleKeyPress}
                  disabled={answerSubmitted}
                  className="w-full text-6xl text-center font-bold border-4 border-gray-300 rounded-xl p-6 focus:border-blue-500 focus:outline-none"
                  placeholder="?"
                  autoFocus
                />
              </div>

              {/* Feedback */}
              {feedback && (
                <div className={`text-center text-3xl font-bold mb-6 ${
                  feedback.includes('SAKTË') ? 'text-green-600' : 'text-red-600'
                }`}>
                  {feedback}
                </div>
              )}

              {/* Submit button */}
              {!answerSubmitted && (
                <Button
                  onClick={submitAnswer}
                  disabled={!userAnswer}
                  size="lg"
                  className="w-full py-8 text-2xl font-bold bg-gradient-to-r from-blue-500 to-purple-600 hover:from-blue-600 hover:to-purple-700 text-white shadow-xl"
                >
                  ✅ Kontrollo
                </Button>
              )}
            </CardContent>
          </Card>
        </div>
      </div>
    );
  }

  // Results screen
  if (gameEnded) {
    const percentage = Math.round((score / questions.length) * 100);
    const isPerfect = percentage === 100;
    const isGreat = percentage >= 80;
    const coinsEarned = score * 5;

    return (
      <div className="min-h-screen bg-gradient-to-br from-red-100 via-orange-100 to-yellow-100 p-8 flex items-center justify-center">
        {isGreat && (
          <Confetti
            width={window.innerWidth}
            height={window.innerHeight}
            recycle={true}
            numberOfPieces={100}
          />
        )}

        <Card className="max-w-2xl w-full shadow-2xl">
          <CardContent className="p-12 text-center">
            <div className="text-9xl mb-6">
              {isPerfect ? '🏆' : isGreat ? '🎸' : '🎯'}
            </div>
            
            <h2 className="text-5xl font-bold mb-4 bg-gradient-to-r from-red-600 to-orange-600 bg-clip-text text-transparent">
              {isPerfect ? 'ROCK STAR!' : isGreat ? 'Fantastike!' : 'Mirë!'}
            </h2>

            <div className="grid grid-cols-2 gap-6 my-8">
              <div className="bg-gradient-to-br from-yellow-50 to-yellow-100 rounded-2xl p-6 border-4 border-yellow-300">
                <div className="text-5xl mb-2">🪙</div>
                <div className="text-3xl font-bold text-yellow-700">{coinsEarned}</div>
                <div className="text-sm text-yellow-600">Monedha</div>
              </div>
              
              <div className="bg-gradient-to-br from-green-50 to-green-100 rounded-2xl p-6 border-4 border-green-300">
                <div className="text-5xl mb-2">📊</div>
                <div className="text-3xl font-bold text-green-700">{percentage}%</div>
                <div className="text-sm text-green-600">Saktësi</div>
              </div>
            </div>

            <div className="flex flex-col gap-4">
              <Button
                onClick={() => {
                  setGameEnded(false);
                  startGame();
                }}
                size="lg"
                className="py-6 text-xl font-bold bg-gradient-to-r from-blue-500 to-purple-600 hover:from-blue-600 hover:to-purple-700"
              >
                🔄 Luaj Përsëri
              </Button>
              
              <Button
                onClick={() => setGameMode(null)}
                size="lg"
                variant="outline"
                className="py-6 text-xl font-bold"
              >
                🎸 Ndrysho Mënyrën
              </Button>

              <Button
                onClick={() => navigate(-1)}
                size="lg"
                variant="ghost"
                className="py-6 text-xl font-bold"
              >
                🏠 Kthehu
              </Button>
            </div>
          </CardContent>
        </Card>
      </div>
    );
  }

  return null;
}
