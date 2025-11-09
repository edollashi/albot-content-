import { useState, useEffect } from 'react';
import { useNavigate } from 'react-router-dom';
import { Button } from '../components/ui/button';
import { Card, CardContent, CardHeader, CardTitle } from '../components/ui/card';
import { Trophy, Star, Zap, Target, Clock, ArrowLeft } from 'lucide-react';

export default function TimesTableRockStars() {
  const navigate = useNavigate();
  const [gameMode, setGameMode] = useState(null); // 'practice', 'challenge', 'test'
  const [selectedTables, setSelectedTables] = useState([]); // Changed to array for multiple selection
  const [currentQuestion, setCurrentQuestion] = useState(null);
  const [score, setScore] = useState(0);
  const [timeLeft, setTimeLeft] = useState(60);
  const [gameStarted, setGameStarted] = useState(false);
  const [answer, setAnswer] = useState('');
  const [streak, setStreak] = useState(0);
  const [questionsAnswered, setQuestionsAnswered] = useState(0);
  const [correctAnswers, setCorrectAnswers] = useState(0);
  const [wrongAnswers, setWrongAnswers] = useState(0);
  const [feedback, setFeedback] = useState(null); // 'correct', 'wrong', or null

  const tables = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12];

  useEffect(() => {
    let timer;
    if (gameStarted && timeLeft > 0) {
      timer = setTimeout(() => setTimeLeft(timeLeft - 1), 1000);
    } else if (timeLeft === 0) {
      endGame();
    }
    return () => clearTimeout(timer);
  }, [timeLeft, gameStarted]);

  const generateQuestion = () => {
    if (!selectedTables || selectedTables.length === 0) return;
    // Pick a random table from selected tables
    const randomTable = selectedTables[Math.floor(Math.random() * selectedTables.length)];
    const num1 = randomTable;
    const num2 = Math.floor(Math.random() * 12) + 1;
    setCurrentQuestion({ num1, num2, answer: num1 * num2 });
  };

  const startGame = (mode) => {
    if (selectedTables.length === 0) {
      alert('Zgjidh të paktën një tabelë!');
      return;
    }
    
    setGameMode(mode);
    setScore(0);
    setStreak(0);
    setQuestionsAnswered(0);
    setCorrectAnswers(0);
    setWrongAnswers(0);
    setFeedback(null);
    setTimeLeft(mode === 'test' ? 60 : mode === 'challenge' ? 120 : 300);
    
    // Generate first question immediately from selected tables
    const randomTable = selectedTables[Math.floor(Math.random() * selectedTables.length)];
    const num1 = randomTable;
    const num2 = Math.floor(Math.random() * 12) + 1;
    setCurrentQuestion({ num1, num2, answer: num1 * num2 });
    
    setGameStarted(true);
  };

  const toggleTableSelection = (table) => {
    if (selectedTables.includes(table)) {
      setSelectedTables(selectedTables.filter(t => t !== table));
    } else {
      setSelectedTables([...selectedTables, table]);
    }
  };

  const selectAllTables = () => {
    setSelectedTables([...tables]);
  };

  const clearSelection = () => {
    setSelectedTables([]);
  };

  const checkAnswer = () => {
    if (!currentQuestion || !answer) return; // Safety check
    
    const isCorrect = parseInt(answer) === currentQuestion.answer;
    
    if (isCorrect) {
      setScore(score + 10 + (streak * 2));
      setStreak(streak + 1);
      setQuestionsAnswered(questionsAnswered + 1);
      setCorrectAnswers(correctAnswers + 1);
      setFeedback('correct');
    } else {
      setStreak(0);
      setWrongAnswers(wrongAnswers + 1);
      setFeedback('wrong');
    }
    
    setAnswer('');
    
    // Show feedback for 800ms then generate next question
    setTimeout(() => {
      setFeedback(null);
      // Generate next question from selected tables
      if (selectedTables && selectedTables.length > 0) {
        const randomTable = selectedTables[Math.floor(Math.random() * selectedTables.length)];
        const num1 = randomTable;
        const num2 = Math.floor(Math.random() * 12) + 1;
        setCurrentQuestion({ num1, num2, answer: num1 * num2 });
      }
    }, 800);
  };

  const endGame = async () => {
    setGameStarted(false);
    
    // Award coins based on performance
    const coinsPerQuestion = 5;
    const coinsEarned = questionsAnswered * coinsPerQuestion;
    
    // Award coins if user is logged in
    const userData = localStorage.getItem("albot_user");
    if (userData && coinsEarned > 0) {
      try {
        const user = JSON.parse(userData);
        const BACKEND_URL = "https://learn-albanian-3.preview.emergentagent.com";
        await fetch(`${BACKEND_URL}/api/school/avatar/${user.id}/add-coins?amount=${coinsEarned}&source=times_table&description=Times Table Rock Stars: ${questionsAnswered} pyetje të sakta&quiz_score=${score}`, {
          method: "POST"
        });
      } catch (error) {
        console.error("Error awarding coins:", error);
      }
    }
  };

  // Main Menu
  if (!gameMode) {
    return (
      <div className="min-h-screen bg-gradient-to-br from-purple-600 via-pink-500 to-red-500 p-6">
        <div className="max-w-6xl mx-auto">
          <Button
            variant="ghost"
            onClick={() => navigate('/subjects')}
            className="mb-6 text-white hover:bg-white/20"
          >
            <ArrowLeft className="w-4 h-4 mr-2" />
            Kthehu
          </Button>

          <div className="text-center mb-12">
            <div className="text-8xl mb-4 animate-bounce">🎸</div>
            <h1 className="text-6xl font-black text-white mb-4 drop-shadow-lg">
              TIMES TABLE
            </h1>
            <h2 className="text-5xl font-black text-yellow-300 mb-4 drop-shadow-lg">
              ROCK STARS
            </h2>
            <p className="text-2xl text-white/90">Mëso tabelën e shumëzimit duke u argëtuar!</p>
          </div>

          {/* Mode Selection Cards */}
          <div className="grid md:grid-cols-3 gap-6 mb-8">
            <Card className="bg-gradient-to-br from-green-400 to-green-600 border-4 border-white shadow-2xl hover:scale-105 transition cursor-pointer" onClick={() => setGameMode('practice')}>
              <CardHeader>
                <div className="text-6xl text-center mb-2">🎯</div>
                <CardTitle className="text-3xl text-white text-center">Stërvitje</CardTitle>
              </CardHeader>
              <CardContent className="text-white text-center">
                <p className="text-lg">Merr kohën tënde dhe mëso!</p>
                <p className="text-sm mt-2 opacity-80">5 minuta</p>
              </CardContent>
            </Card>

            <Card className="bg-gradient-to-br from-orange-400 to-orange-600 border-4 border-white shadow-2xl hover:scale-105 transition cursor-pointer" onClick={() => setGameMode('challenge')}>
              <CardHeader>
                <div className="text-6xl text-center mb-2">⚡</div>
                <CardTitle className="text-3xl text-white text-center">Sfidë</CardTitle>
              </CardHeader>
              <CardContent className="text-white text-center">
                <p className="text-lg">Sa shumë mund të përgjigjesësh?</p>
                <p className="text-sm mt-2 opacity-80">2 minuta</p>
              </CardContent>
            </Card>

            <Card className="bg-gradient-to-br from-red-500 to-red-700 border-4 border-white shadow-2xl hover:scale-105 transition cursor-pointer" onClick={() => setGameMode('test')}>
              <CardHeader>
                <div className="text-6xl text-center mb-2">🏆</div>
                <CardTitle className="text-3xl text-white text-center">Test</CardTitle>
              </CardHeader>
              <CardContent className="text-white text-center">
                <p className="text-lg">Testo shpejtësinë tënde!</p>
                <p className="text-sm mt-2 opacity-80">1 minutë</p>
              </CardContent>
            </Card>
          </div>
        </div>
      </div>
    );
  }

  // Table Selection
  if (gameMode && !gameStarted) {
    return (
      <div className="min-h-screen bg-gradient-to-br from-purple-600 via-pink-500 to-red-500 p-6">
        <div className="max-w-6xl mx-auto">
          <Button
            variant="ghost"
            onClick={() => { setGameMode(null); setSelectedTables([]); }}
            className="mb-6 text-white hover:bg-white/20"
          >
            <ArrowLeft className="w-4 h-4 mr-2" />
            Kthehu
          </Button>

          <div className="text-center mb-8">
            <h2 className="text-5xl font-black text-white mb-4">
              Zgjidh Tabelat 🎯
            </h2>
            <p className="text-2xl text-white/90 mb-4">
              Kliko për të zgjedhur shumë tabela njëkohësisht!
            </p>
            <div className="text-3xl text-yellow-300 font-bold">
              {selectedTables.length > 0 
                ? `${selectedTables.length} tabelë të zgjedhura: ${selectedTables.sort((a,b) => a-b).join(', ')}×` 
                : 'Nuk është zgjedhur asnjë tabelë'}
            </div>
          </div>

          {/* Quick Select Buttons */}
          <div className="flex gap-4 justify-center mb-6">
            <Button
              onClick={selectAllTables}
              className="bg-green-500 hover:bg-green-600 text-white px-8 py-4 text-lg font-bold"
            >
              ✓ Zgjidh Të Gjitha
            </Button>
            <Button
              onClick={clearSelection}
              className="bg-red-500 hover:bg-red-600 text-white px-8 py-4 text-lg font-bold"
            >
              ✕ Pastro
            </Button>
          </div>

          {/* Table Grid */}
          <div className="grid grid-cols-4 md:grid-cols-6 gap-4 mb-8">
            {tables.map(table => (
              <Button
                key={table}
                onClick={() => toggleTableSelection(table)}
                className={`h-24 text-4xl font-black shadow-lg hover:scale-110 transition ${
                  selectedTables.includes(table)
                    ? 'bg-yellow-300 text-purple-600 border-4 border-white'
                    : 'bg-white text-purple-600 hover:bg-gray-100'
                }`}
              >
                {table}×
              </Button>
            ))}
          </div>

          {/* Start Game Button */}
          <div className="text-center">
            <Button
              onClick={() => startGame(gameMode)}
              disabled={selectedTables.length === 0}
              className="h-20 px-16 text-3xl font-black bg-gradient-to-r from-green-400 to-blue-500 hover:from-green-500 hover:to-blue-600 text-white shadow-2xl disabled:opacity-50 disabled:cursor-not-allowed"
            >
              🚀 Fillo Lojën!
            </Button>
            {selectedTables.length === 0 && (
              <p className="text-white text-xl mt-4">⬆️ Zgjidh të paktën një tabelë për të filluar</p>
            )}
          </div>
        </div>
      </div>
    );
  }

  // Game Screen
  if (gameStarted && currentQuestion) {
    return (
      <div className="min-h-screen bg-gradient-to-br from-blue-600 via-purple-600 to-pink-600 p-6">
        <div className="max-w-4xl mx-auto">
          {/* Stats Header */}
          <div className="grid grid-cols-5 gap-3 mb-8">
            <Card className="bg-white/90">
              <CardContent className="pt-3 text-center">
                <Clock className="w-6 h-6 mx-auto mb-1 text-blue-600" />
                <div className="text-2xl font-black">{timeLeft}s</div>
                <div className="text-xs text-gray-600">Koha</div>
              </CardContent>
            </Card>
            <Card className="bg-white/90">
              <CardContent className="pt-3 text-center">
                <Trophy className="w-6 h-6 mx-auto mb-1 text-yellow-600" />
                <div className="text-2xl font-black">{score}</div>
                <div className="text-xs text-gray-600">Pikët</div>
              </CardContent>
            </Card>
            <Card className="bg-green-100 border-2 border-green-500">
              <CardContent className="pt-3 text-center">
                <div className="text-3xl mb-1">✅</div>
                <div className="text-2xl font-black text-green-600">{correctAnswers}</div>
                <div className="text-xs text-green-700 font-bold">Saktë</div>
              </CardContent>
            </Card>
            <Card className="bg-red-100 border-2 border-red-500">
              <CardContent className="pt-3 text-center">
                <div className="text-3xl mb-1">❌</div>
                <div className="text-2xl font-black text-red-600">{wrongAnswers}</div>
                <div className="text-xs text-red-700 font-bold">Gabim</div>
              </CardContent>
            </Card>
            <Card className="bg-white/90">
              <CardContent className="pt-3 text-center">
                <Zap className="w-6 h-6 mx-auto mb-1 text-orange-600" />
                <div className="text-2xl font-black">{streak}🔥</div>
                <div className="text-xs text-gray-600">Streak</div>
              </CardContent>
            </Card>
          </div>

          {/* Question Card */}
          <Card className={`shadow-2xl mb-8 transition-all duration-300 ${
            feedback === 'correct' ? 'bg-green-500 scale-105' : 
            feedback === 'wrong' ? 'bg-red-500 scale-105' : 
            'bg-white'
          }`}>
            <CardContent className="pt-12 pb-12 text-center">
              {/* Feedback Animation */}
              {feedback && (
                <div className="text-9xl mb-4 animate-bounce">
                  {feedback === 'correct' ? '✅' : '❌'}
                </div>
              )}
              
              {feedback && feedback === 'wrong' && (
                <div className="text-4xl font-black text-white mb-4">
                  Përgjigja e saktë: {currentQuestion.answer}
                </div>
              )}
              
              {!feedback && (
                <>
                  <div className="text-9xl font-black text-purple-600 mb-8">
                    {currentQuestion.num1} × {currentQuestion.num2} = ?
                  </div>
                  <input
                    type="number"
                    value={answer}
                    onChange={(e) => setAnswer(e.target.value)}
                    onKeyPress={(e) => e.key === 'Enter' && checkAnswer()}
                    className="text-6xl font-black text-center w-64 border-4 border-purple-600 rounded-2xl p-4 focus:outline-none focus:ring-4 focus:ring-yellow-400"
                    autoFocus
                    placeholder="?"
                    disabled={feedback !== null}
                  />
                </>
              )}
            </CardContent>
          </Card>

          <div className="flex gap-4 justify-center">
            <Button
              onClick={checkAnswer}
              disabled={!answer}
              className="h-20 text-3xl font-black bg-green-500 hover:bg-green-600 px-12 disabled:opacity-50"
            >
              ✓ Kontrollo
            </Button>
            <Button
              onClick={endGame}
              variant="destructive"
              className="h-20 text-3xl font-black px-12"
            >
              ✕ Ndalo
            </Button>
          </div>
        </div>
      </div>
    );
  }

  // Results Screen
  const coinsEarned = correctAnswers * 5;
  const totalQuestions = correctAnswers + wrongAnswers;
  const accuracy = totalQuestions > 0 ? Math.round((correctAnswers / totalQuestions) * 100) : 0;
  
  return (
    <div className="min-h-screen bg-gradient-to-br from-green-600 via-blue-600 to-purple-600 p-6 flex items-center justify-center">
      <Card className="max-w-3xl w-full bg-white shadow-2xl">
        <CardHeader className="text-center">
          <div className="text-9xl mb-4">🏆</div>
          <CardTitle className="text-5xl font-black text-purple-600">Rezultati Final!</CardTitle>
        </CardHeader>
        <CardContent className="text-center">
          <div className="text-8xl font-black text-yellow-600 mb-6">{score}</div>
          
          {/* Stats Grid */}
          <div className="grid grid-cols-3 gap-4 mb-6 max-w-lg mx-auto">
            <div className="bg-green-100 rounded-xl p-4 border-2 border-green-500">
              <div className="text-4xl mb-2">✅</div>
              <div className="text-3xl font-black text-green-600">{correctAnswers}</div>
              <div className="text-sm font-bold text-green-700">Të Sakta</div>
            </div>
            <div className="bg-red-100 rounded-xl p-4 border-2 border-red-500">
              <div className="text-4xl mb-2">❌</div>
              <div className="text-3xl font-black text-red-600">{wrongAnswers}</div>
              <div className="text-sm font-bold text-red-700">Gabime</div>
            </div>
            <div className="bg-blue-100 rounded-xl p-4 border-2 border-blue-500">
              <div className="text-4xl mb-2">📊</div>
              <div className="text-3xl font-black text-blue-600">{accuracy}%</div>
              <div className="text-sm font-bold text-blue-700">Saktësia</div>
            </div>
          </div>
          
          <p className="text-xl text-gray-600 mb-6">Streak më i mirë: {streak}🔥</p>
          
          {/* Coins Earned */}
          <div className="bg-gradient-to-r from-yellow-400 to-orange-400 rounded-2xl p-6 mb-8 shadow-xl">
            <div className="text-5xl mb-2">🪙</div>
            <div className="text-3xl font-black text-white mb-2">
              +{coinsEarned} Monedha!
            </div>
            <p className="text-white/90">
              {accuracy >= 90 ? "Perfekt! Je një yll! ⭐" : 
               accuracy >= 70 ? "Shkëlqyer! Vazhdo kështu! 🎉" : 
               "Mirë! Vazhdo të praktikosh! 💪"}
            </p>
          </div>
          
          <div className="flex gap-4 justify-center">
            <Button
              onClick={() => { setGameStarted(false); }}
              className="h-16 text-2xl font-black bg-blue-500 hover:bg-blue-600 px-8"
            >
              Luaj Përsëri
            </Button>
            <Button
              onClick={() => { setGameMode(null); setSelectedTables([]); }}
              variant="outline"
              className="h-16 text-2xl font-black px-8"
            >
              Menu Kryesor
            </Button>
          </div>
        </CardContent>
      </Card>
    </div>
  );
}
