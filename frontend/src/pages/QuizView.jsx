import { useState, useEffect } from "react";
import { useParams, useNavigate } from "react-router-dom";
import axios from "axios";
import { API } from "../App";
import { Button } from "../components/ui/button";
import { Progress } from "../components/ui/progress";
import { ArrowLeft, Check, X, Sparkles, Trophy, Star } from "lucide-react";
import { toast } from "sonner";
import confetti from "canvas-confetti";

export default function QuizView() {
  const { quizId } = useParams();
  const navigate = useNavigate();
  const [user, setUser] = useState(null);
  const [quiz, setQuiz] = useState(null);
  const [currentQuestion, setCurrentQuestion] = useState(0);
  const [selectedAnswer, setSelectedAnswer] = useState(null);
  const [answers, setAnswers] = useState([]);
  const [showResult, setShowResult] = useState(false);
  const [result, setResult] = useState(null);
  const [loading, setLoading] = useState(true);
  const [aiFeedback, setAiFeedback] = useState("");
  const [aiModel, setAiModel] = useState("gpt-4o");
  const [showFeedback, setShowFeedback] = useState(false);
  const [isCorrect, setIsCorrect] = useState(null);
  const [detailedResults, setDetailedResults] = useState([]);

  useEffect(() => {
    const userData = localStorage.getItem("albot_user");
    if (!userData) {
      navigate("/");
      return;
    }
    
    setUser(JSON.parse(userData));
    loadQuiz();
  }, [quizId]);

  // Shuffle array utility
  const shuffleArray = (array) => {
    const newArray = [...array];
    for (let i = newArray.length - 1; i > 0; i--) {
      const j = Math.floor(Math.random() * (i + 1));
      [newArray[i], newArray[j]] = [newArray[j], newArray[i]];
    }
    return newArray;
  };

  const loadQuiz = async () => {
    try {
      const response = await axios.get(`${API}/quizzes/${quizId}`);
      const quizData = response.data;
      
      // Shuffle options for each question and track correct answer
      const shuffledQuestions = quizData.questions.map(question => {
        const correctAnswerText = question.options[question.correct_answer];
        const shuffledOptions = shuffleArray(question.options);
        const newCorrectIndex = shuffledOptions.indexOf(correctAnswerText);
        
        return {
          ...question,
          options: shuffledOptions,
          correct_answer: newCorrectIndex
        };
      });
      
      setQuiz({
        ...quizData,
        questions: shuffledQuestions
      });
    } catch (error) {
      console.error(error);
      toast.error("Loading error");
    }
    setLoading(false);
  };

  const handleAnswerSelect = (index) => {
    if (showFeedback) return; // Don't allow changing after feedback
    setSelectedAnswer(index);
  };

  const handleCheckAnswer = () => {
    if (selectedAnswer === null) {
      toast.warning(user?.language === "sq" ? "Zgjidh një përgjigje!" : "Select an answer!");
      return;
    }

    const question = quiz.questions[currentQuestion];
    const correct = selectedAnswer === question.correct_answer;
    setIsCorrect(correct);
    setShowFeedback(true);

    // Store detailed result
    const newDetailedResults = [...detailedResults, {
      questionIndex: currentQuestion,
      question: user?.language === "sq" ? question.question_sq : question.question_en,
      userAnswer: question.options[selectedAnswer],
      correctAnswer: question.options[question.correct_answer],
      isCorrect: correct,
      explanation: user?.language === "sq" ? question.explanation_sq : question.explanation_en
    }];
    setDetailedResults(newDetailedResults);
  };

  const handleNext = () => {
    if (!showFeedback) {
      toast.warning(user?.language === "sq" ? "Kliko 'Kontrollo' fillimisht!" : "Click 'Check' first!");
      return;
    }

    const newAnswers = [...answers, selectedAnswer];
    setAnswers(newAnswers);

    if (currentQuestion < quiz.questions.length - 1) {
      setCurrentQuestion(currentQuestion + 1);
      setSelectedAnswer(null);
      setShowFeedback(false);
      setIsCorrect(null);
    } else {
      submitQuiz(newAnswers);
    }
  };

  const submitQuiz = async (finalAnswers) => {
    try {
      const response = await axios.post(`${API}/quizzes/submit`, {
        user_id: user.id,
        quiz_id: quizId,
        answers: finalAnswers
      });
      
      setResult(response.data);
      setShowResult(true);
      
      // Award coins based on score
      const score = response.data.score;
      const total = response.data.total;
      const percentage = response.data.percentage;
      
      // Calculate coins: base 10 + bonus for high scores
      let coinsEarned = 10;
      if (percentage >= 90) coinsEarned = 30;
      else if (percentage >= 80) coinsEarned = 25;
      else if (percentage >= 70) coinsEarned = 20;
      else if (percentage >= 60) coinsEarned = 15;
      
      // Award coins via API
      try {
        const BACKEND_URL = process.env.REACT_APP_BACKEND_URL || "https://learning-platform-23.preview.emergentagent.com";
        await fetch(`${BACKEND_URL}/api/school/avatar/${user.id}/add-coins?amount=${coinsEarned}&source=quiz_completion&description=Kuiz i plotësuar: ${quiz.title_sq}&quiz_score=${percentage}`, {
          method: "POST"
        });
        
        // Show coins notification
        setTimeout(() => {
          toast.success(`🎉 Fitove ${coinsEarned} monedha! 🪙`);
        }, 1000);
      } catch (coinError) {
        console.error("Error awarding coins:", coinError);
      }
      
      // Trigger confetti for good scores
      if (response.data.percentage >= 80) {
        confetti({
          particleCount: 100,
          spread: 70,
          origin: { y: 0.6 }
        });
      }

      // Get AI feedback for the last question
      const lastQuestion = quiz.questions[quiz.questions.length - 1];
      const lastAnswer = finalAnswers[finalAnswers.length - 1];
      if (lastAnswer !== lastQuestion.correct_answer) {
        getAIFeedback(lastQuestion, lastAnswer);
      }
    } catch (error) {
      console.error(error);
      toast.error("Submission error");
    }
  };

  const getAIFeedback = async (question, userAnswerIndex) => {
    try {
      const response = await axios.post(`${API}/ai-feedback`, {
        question: user.language === "sq" ? question.question_sq : question.question_en,
        user_answer: question.options[userAnswerIndex],
        correct_answer: question.options[question.correct_answer],
        language: user.language,
        ai_model: aiModel
      });
      
      setAiFeedback(response.data.feedback);
    } catch (error) {
      console.error(error);
    }
  };

  if (!user || loading || !quiz) return (
    <div className="min-h-screen flex items-center justify-center">
      <div className="animate-spin w-12 h-12 border-4 border-blue-500 border-t-transparent rounded-full"></div>
    </div>
  );

  if (showResult) {
    const percentage = result.percentage;
    const isExcellent = percentage >= 80;
    const isGood = percentage >= 60;
    const wrongQuestions = detailedResults.filter(r => !r.isCorrect);

    return (
      <div className="min-h-screen bg-gradient-to-br from-amber-100 via-yellow-50 to-orange-100 p-4 py-8">
        <div className="max-w-4xl mx-auto space-y-6">
          
          {/* Summary Card */}
          <div className="bg-white rounded-3xl shadow-2xl p-8 md:p-12 text-center">
            {/* Icon */}
            <div className="mb-6">
              {isExcellent ? (
                <div className="inline-flex items-center justify-center w-24 h-24 bg-gradient-to-br from-yellow-400 to-orange-500 rounded-full shadow-lg animate-bounce">
                  <Trophy className="w-12 h-12 text-white" />
                </div>
              ) : isGood ? (
                <div className="inline-flex items-center justify-center w-24 h-24 bg-gradient-to-br from-blue-400 to-purple-500 rounded-full shadow-lg animate-pulse">
                  <Star className="w-12 h-12 text-white" />
                </div>
              ) : (
                <div className="inline-flex items-center justify-center w-24 h-24 bg-gradient-to-br from-gray-400 to-gray-500 rounded-full shadow-lg">
                  <Sparkles className="w-12 h-12 text-white" />
                </div>
              )}
            </div>

            <h1 className="text-4xl font-bold mb-4" style={{fontFamily: 'Fredoka'}}>
              {isExcellent
                ? (user.language === "sq" ? "Shkëlqyer!" : "Excellent!")
                : isGood
                ? (user.language === "sq" ? "Mirë!" : "Good!")
                : (user.language === "sq" ? "Vazhdo Përpara!" : "Keep Going!")
              }
            </h1>

            <div className="text-6xl font-bold mb-6">
              <span className={`${
                isExcellent ? "text-yellow-500" : isGood ? "text-blue-500" : "text-gray-500"
              }`}>
                {result.score}/{result.total}
              </span>
            </div>

            <div className="text-2xl font-semibold mb-8 text-gray-700">
              {percentage}%
            </div>

          {/* Badges */}
          {result.badges_earned && result.badges_earned.length > 0 && (
            <div className="mb-8">
              <h3 className="text-lg font-semibold mb-3">
                {user.language === "sq" ? "Shabllone të fituara:" : "Badges earned:"}
              </h3>
              <div className="flex justify-center gap-3 flex-wrap">
                {result.badges_earned.map((badge, index) => (
                  <div key={index} className="px-4 py-2 bg-gradient-to-r from-yellow-400 to-orange-400 text-white rounded-full font-semibold shadow-lg">
                    {badge === "perfect_score" ? "🏆 " : "⭐ "}
                    {badge.replace("_", " ").toUpperCase()}
                  </div>
                ))}
              </div>
            </div>
          )}

          {/* AI Feedback */}
          {aiFeedback && (
            <div className="mb-8 p-6 bg-blue-50 rounded-2xl border-2 border-blue-200">
              <div className="flex items-center gap-2 mb-3">
                <Sparkles className="w-5 h-5 text-blue-600" />
                <h3 className="font-semibold text-blue-900">
                  {user.language === "sq" ? "Feedback nga ALBOT" : "Feedback from ALBOT"}
                </h3>
              </div>
              <p className="text-gray-700">{aiFeedback}</p>
            </div>
          )}

          {/* AI Model Selector */}
          <div className="mb-8">
            <p className="text-sm text-gray-600 mb-3">
              {user.language === "sq" ? "Modeli AI i përdorur:" : "AI Model used:"}
            </p>
            <div className="flex justify-center gap-2 flex-wrap">
              <button
                onClick={() => setAiModel("gpt-4o")}
                className={`px-4 py-2 rounded-lg font-semibold transition-all ${
                  aiModel === "gpt-4o"
                    ? "bg-green-500 text-white"
                    : "bg-gray-200 text-gray-700 hover:bg-gray-300"
                }`}
              >
                GPT-4o
              </button>
              <button
                onClick={() => setAiModel("claude-3-7-sonnet-20250219")}
                className={`px-4 py-2 rounded-lg font-semibold transition-all ${
                  aiModel === "claude-3-7-sonnet-20250219"
                    ? "bg-purple-500 text-white"
                    : "bg-gray-200 text-gray-700 hover:bg-gray-300"
                }`}
              >
                Claude
              </button>
              <button
                onClick={() => setAiModel("gemini-2.0-flash")}
                className={`px-4 py-2 rounded-lg font-semibold transition-all ${
                  aiModel === "gemini-2.0-flash"
                    ? "bg-blue-500 text-white"
                    : "bg-gray-200 text-gray-700 hover:bg-gray-300"
                }`}
              >
                Gemini
              </button>
            </div>
          </div>

            <div className="flex gap-4 justify-center">
              <Button
                data-testid="back-subjects-btn"
                variant="outline"
                onClick={() => navigate("/subjects")}
                className="px-6 py-6 text-base rounded-xl"
              >
                {user.language === "sq" ? "Lëndët" : "Subjects"}
              </Button>
              <Button
                data-testid="dashboard-btn"
                onClick={() => navigate(`/dashboard/${user.id}`)}
                className="px-6 py-6 text-base bg-gradient-to-r from-blue-500 to-purple-500 hover:from-blue-600 hover:to-purple-600 text-white rounded-xl"
              >
                {user.language === "sq" ? "Profili Im" : "My Profile"}
              </Button>
            </div>
          </div>

          {/* Wrong Questions Section */}
          {wrongQuestions.length > 0 && (
            <div className="bg-white rounded-3xl shadow-xl p-6 md:p-8">
              <h2 className="text-2xl font-bold mb-6 text-red-600 flex items-center gap-2" style={{fontFamily: 'Fredoka'}}>
                <X className="w-6 h-6" />
                {user.language === "sq" ? "Pyetjet e Gabuara" : "Wrong Answers"}
              </h2>
              <p className="text-gray-600 mb-6">
                {user.language === "sq" 
                  ? "Shiko shpjegimet për të kuptuar ku ke gabuar:"
                  : "Review explanations to understand where you went wrong:"}
              </p>
              
              <div className="space-y-6">
                {wrongQuestions.map((item, index) => (
                  <div key={index} className="border-2 border-red-100 rounded-xl p-6 bg-red-50">
                    {/* Question */}
                    <div className="mb-4">
                      <span className="inline-block px-3 py-1 bg-red-500 text-white rounded-full text-sm font-semibold mb-3">
                        {user.language === "sq" ? "Pyetja" : "Question"} {item.questionIndex + 1}
                      </span>
                      <p className="text-lg font-semibold text-gray-800">{item.question}</p>
                    </div>

                    {/* User's Answer */}
                    <div className="mb-3 p-4 bg-red-100 border-l-4 border-red-500 rounded">
                      <p className="text-sm font-semibold text-red-700 mb-1">
                        {user.language === "sq" ? "Përgjigjja jote:" : "Your answer:"}
                      </p>
                      <p className="text-gray-800">{item.userAnswer}</p>
                    </div>

                    {/* Correct Answer */}
                    <div className="mb-4 p-4 bg-green-100 border-l-4 border-green-500 rounded">
                      <p className="text-sm font-semibold text-green-700 mb-1">
                        {user.language === "sq" ? "Përgjigjja e saktë:" : "Correct answer:"}
                      </p>
                      <p className="text-gray-800">{item.correctAnswer}</p>
                    </div>

                    {/* Explanation */}
                    <div className="p-4 bg-blue-50 border-l-4 border-blue-400 rounded">
                      <p className="text-sm font-semibold text-blue-700 mb-1 flex items-center gap-2">
                        <Sparkles className="w-4 h-4" />
                        {user.language === "sq" ? "Shpjegimi:" : "Explanation:"}
                      </p>
                      <p className="text-gray-700">{item.explanation}</p>
                    </div>
                  </div>
                ))}
              </div>

              {/* Try Again Button */}
              <div className="mt-8 text-center">
                <Button
                  data-testid="try-again-btn"
                  onClick={() => window.location.reload()}
                  className="px-8 py-6 text-lg font-bold bg-gradient-to-r from-orange-500 to-red-500 hover:from-orange-600 hover:to-red-600 text-white rounded-xl shadow-lg"
                >
                  {user.language === "sq" ? "Riprovo Kuizin" : "Try Again"}
                </Button>
              </div>
            </div>
          )}
        </div>
      </div>
    );
  }

  const question = quiz.questions[currentQuestion];
  const progress = ((currentQuestion + 1) / quiz.questions.length) * 100;

  return (
    <div className="min-h-screen bg-gradient-to-br from-rose-100 via-pink-50 to-fuchsia-100">
      {/* Header */}
      <div className="bg-white/80 backdrop-blur-sm border-b border-gray-200 sticky top-0 z-50">
        <div className="container mx-auto px-4 py-4">
          <div className="flex items-center justify-between mb-3">
            <Button
              data-testid="back-btn"
              variant="ghost"
              onClick={() => navigate(-1)}
              className="flex items-center gap-2"
            >
              <ArrowLeft className="w-5 h-5" />
              {user.language === "sq" ? "Prapa" : "Back"}
            </Button>
            
            <span className="font-semibold text-lg">
              {user.language === "sq" ? "Pyetja" : "Question"} {currentQuestion + 1}/{quiz.questions.length}
            </span>
          </div>
          
          <Progress value={progress} className="h-2" />
        </div>
      </div>

      <div className="container mx-auto px-4 py-12">
        <div className="max-w-3xl mx-auto">
          {/* Question */}
          <div className="bg-white rounded-3xl shadow-xl p-8 md:p-12 mb-8">
            <h2 className="text-2xl md:text-3xl font-bold mb-8" style={{fontFamily: 'Fredoka'}}>
              {user.language === "sq" ? question.question_sq : question.question_en}
            </h2>

            {/* Options */}
            <div className="space-y-4">
              {question.options.map((option, index) => {
                let buttonClass = "bg-gray-100 text-gray-800 hover:bg-gray-200 hover:shadow-md";
                
                if (showFeedback) {
                  if (index === question.correct_answer) {
                    buttonClass = "bg-gradient-to-r from-green-400 to-green-600 text-white shadow-lg";
                  } else if (index === selectedAnswer) {
                    buttonClass = "bg-gradient-to-r from-red-400 to-red-600 text-white shadow-lg";
                  }
                } else if (selectedAnswer === index) {
                  buttonClass = "bg-gradient-to-r from-blue-500 to-purple-500 text-white shadow-lg scale-105";
                }

                return (
                  <button
                    key={index}
                    data-testid={`option-${index}`}
                    onClick={() => handleAnswerSelect(index)}
                    disabled={showFeedback}
                    className={`w-full p-6 rounded-2xl text-left font-semibold text-lg transition-all flex items-center gap-3 ${buttonClass} ${showFeedback ? 'cursor-not-allowed' : ''}`}
                  >
                    <span className="flex-shrink-0 w-8 h-8 flex items-center justify-center bg-white/20 rounded-full">
                      {String.fromCharCode(65 + index)}
                    </span>
                    <span className="flex-1">{option}</span>
                    {showFeedback && index === question.correct_answer && (
                      <Check className="w-6 h-6 flex-shrink-0" />
                    )}
                    {showFeedback && index === selectedAnswer && index !== question.correct_answer && (
                      <X className="w-6 h-6 flex-shrink-0" />
                    )}
                  </button>
                );
              })}
            </div>

            {/* Feedback Section */}
            {showFeedback && (
              <div className={`mt-6 p-6 rounded-2xl border-2 ${
                isCorrect 
                  ? 'bg-green-50 border-green-300' 
                  : 'bg-red-50 border-red-300'
              }`}>
                <div className="flex items-start gap-3">
                  {isCorrect ? (
                    <div className="flex-shrink-0 w-10 h-10 bg-green-500 rounded-full flex items-center justify-center">
                      <Check className="w-6 h-6 text-white" />
                    </div>
                  ) : (
                    <div className="flex-shrink-0 w-10 h-10 bg-red-500 rounded-full flex items-center justify-center">
                      <X className="w-6 h-6 text-white" />
                    </div>
                  )}
                  <div className="flex-1">
                    <h3 className={`font-bold text-lg mb-2 ${isCorrect ? 'text-green-800' : 'text-red-800'}`}>
                      {isCorrect 
                        ? (user.language === "sq" ? "E saktë! Shkëlqyer!" : "Correct! Excellent!")
                        : (user.language === "sq" ? "Jo e saktë" : "Incorrect")
                      }
                    </h3>
                    <p className="text-gray-700">
                      <strong>{user.language === "sq" ? "Shpjegimi:" : "Explanation:"}</strong>{" "}
                      {user.language === "sq" ? question.explanation_sq : question.explanation_en}
                    </p>
                  </div>
                </div>
              </div>
            )}
          </div>

          {/* Action Buttons */}
          <div className="flex gap-4">
            {!showFeedback ? (
              <Button
                data-testid="check-btn"
                onClick={handleCheckAnswer}
                disabled={selectedAnswer === null}
                className="w-full h-16 text-xl font-bold bg-gradient-to-r from-blue-500 to-indigo-500 hover:from-blue-600 hover:to-indigo-600 text-white rounded-2xl shadow-lg disabled:opacity-50 disabled:cursor-not-allowed"
              >
                {user.language === "sq" ? "Kontrollo" : "Check Answer"}
              </Button>
            ) : (
              <Button
                data-testid="next-btn"
                onClick={handleNext}
                className="w-full h-16 text-xl font-bold bg-gradient-to-r from-pink-500 to-rose-500 hover:from-pink-600 hover:to-rose-600 text-white rounded-2xl shadow-lg"
              >
                {currentQuestion < quiz.questions.length - 1
                  ? (user.language === "sq" ? "Vazhdo" : "Continue")
                  : (user.language === "sq" ? "Përfundo" : "Finish")
                }
              </Button>
            )}
          </div>
        </div>
      </div>
    </div>
  );
}