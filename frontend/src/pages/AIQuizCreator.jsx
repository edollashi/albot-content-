import { useState } from "react";
import { useNavigate } from "react-router-dom";
import { Card, CardContent, CardHeader, CardTitle } from "../components/ui/card";
import { Button } from "../components/ui/button";
import { ArrowLeft, Sparkles, Brain, Zap, Target } from "lucide-react";
import { toast } from "sonner";

const BACKEND_URL = process.env.REACT_APP_BACKEND_URL || "https://learn-albanian-3.preview.emergentagent.com";

export default function AIQuizCreator() {
  const navigate = useNavigate();
  const [step, setStep] = useState(1); // 1: Select topic, 2: Generating, 3: Ready
  const [selectedSubject, setSelectedSubject] = useState("");
  const [selectedTopic, setSelectedTopic] = useState("");
  const [difficulty, setDifficulty] = useState("medium");
  const [questionCount, setQuestionCount] = useState(5);
  const [generating, setGenerating] = useState(false);
  const [generatedQuizId, setGeneratedQuizId] = useState(null);

  const subjects = [
    { id: "math", name_sq: "Matematikë", emoji: "🔢", topics: ["Mbledhje dhe Zbritje", "Shumëzim dhe Pjesëtim", "Thyesat", "Gjeometri", "Algjebër"] },
    { id: "science", name_sq: "Shkencë", emoji: "🔬", topics: ["Biologji", "Fizikë", "Kimi", "Trupi Njerëzor", "Mjedi"] },
    { id: "albanian", name_sq: "Gjuha Shqipe", emoji: "📖", topics: ["Gramatikë", "Drejtshkrim", "Lexim dhe Kuptim", "Shkrim Krijues", "Letërsi"] },
    { id: "history", name_sq: "Histori", emoji: "📜", topics: ["Shqipëria e Lashtë", "Skënderbeu", "Pavarësia", "Shekulli 20", "Kultura"] },
    { id: "geography", name_sq: "Gjeografi", emoji: "🌍", topics: ["Shqipëria", "Europa", "Kontinentet", "Klima", "Hartografia"] }
  ];

  const difficulties = [
    { id: "easy", name_sq: "E Lehtë", emoji: "😊", color: "bg-green-500" },
    { id: "medium", name_sq: "Mesatare", emoji: "🤔", color: "bg-yellow-500" },
    { id: "hard", name_sq: "E Vështirë", emoji: "🔥", color: "bg-red-500" }
  ];

  const handleGenerateQuiz = async () => {
    if (!selectedSubject || !selectedTopic) {
      toast.error("Zgjidh lëndën dhe temën!");
      return;
    }

    setGenerating(true);
    setStep(2);

    try {
      // Get user from localStorage
      const userData = localStorage.getItem("albot_user");
      let ageGroup = "6-10";
      
      if (userData) {
        const user = JSON.parse(userData);
        ageGroup = user.age_group || "6-10";
      }

      const response = await fetch(`${BACKEND_URL}/api/quizzes/generate`, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({
          subject: selectedSubject,
          topic: selectedTopic,
          age_group: ageGroup,
          question_count: questionCount,
          difficulty: difficulty,
          language: "sq"
        })
      });

      if (response.ok) {
        const result = await response.json();
        setGeneratedQuizId(result.quiz_id);
        setStep(3);
        toast.success("✨ Kuizi u krijua me sukses!");
      } else {
        toast.error("Gabim në krijimin e kuizit");
        setStep(1);
      }
    } catch (error) {
      console.error("Error generating quiz:", error);
      toast.error("Gabim në krijimin e kuizit");
      setStep(1);
    }

    setGenerating(false);
  };

  const handleStartQuiz = () => {
    const userData = localStorage.getItem("albot_user");
    if (userData) {
      const user = JSON.parse(userData);
      navigate(`/quiz/${generatedQuizId}?userId=${user.id}`);
    } else {
      navigate(`/quiz/${generatedQuizId}?userId=demo-user`);
    }
  };

  // Step 1: Topic Selection
  if (step === 1) {
    return (
      <div className="min-h-screen bg-gradient-to-br from-purple-50 via-pink-50 to-blue-50">
        <div className="container mx-auto px-4 py-8">
          <Button
            variant="ghost"
            onClick={() => navigate(-1)}
            className="mb-6"
          >
            <ArrowLeft className="w-5 h-5 mr-2" />
            Kthehu
          </Button>

          <div className="text-center mb-8">
            <div className="text-6xl mb-4">🤖✨</div>
            <h1 className="text-5xl font-black mb-3" style={{fontFamily: 'Fredoka'}}>
              <span className="bg-gradient-to-r from-purple-600 to-pink-600 bg-clip-text text-transparent">
                Krijo Kuizin Tënd me AI
              </span>
            </h1>
            <p className="text-xl text-gray-600">
              Zgjidhni temën dhe AI do të krijojë një kuiz të personalizuar për ju!
            </p>
          </div>

          {/* Subject Selection */}
          <div className="max-w-4xl mx-auto mb-8">
            <h2 className="text-2xl font-bold mb-4">1️⃣ Zgjidhni Lëndën</h2>
            <div className="grid grid-cols-2 md:grid-cols-3 gap-4">
              {subjects.map(subject => (
                <Card
                  key={subject.id}
                  className={`cursor-pointer hover:shadow-xl transition border-4 ${
                    selectedSubject === subject.id ? 'border-purple-500 bg-purple-50' : 'border-gray-200'
                  }`}
                  onClick={() => {
                    setSelectedSubject(subject.id);
                    setSelectedTopic(""); // Reset topic when subject changes
                  }}
                >
                  <CardContent className="text-center py-6">
                    <div className="text-5xl mb-2">{subject.emoji}</div>
                    <div className="font-bold text-lg">{subject.name_sq}</div>
                  </CardContent>
                </Card>
              ))}
            </div>
          </div>

          {/* Topic Selection */}
          {selectedSubject && (
            <div className="max-w-4xl mx-auto mb-8">
              <h2 className="text-2xl font-bold mb-4">2️⃣ Zgjidhni Temën</h2>
              <div className="grid grid-cols-1 md:grid-cols-2 gap-3">
                {subjects.find(s => s.id === selectedSubject)?.topics.map((topic, idx) => (
                  <Button
                    key={idx}
                    variant={selectedTopic === topic ? "default" : "outline"}
                    className={`h-auto py-4 text-lg justify-start ${
                      selectedTopic === topic ? 'bg-purple-600 hover:bg-purple-700' : ''
                    }`}
                    onClick={() => setSelectedTopic(topic)}
                  >
                    <Target className="w-5 h-5 mr-3" />
                    {topic}
                  </Button>
                ))}
              </div>
            </div>
          )}

          {/* Difficulty & Question Count */}
          {selectedTopic && (
            <div className="max-w-4xl mx-auto mb-8">
              <h2 className="text-2xl font-bold mb-4">3️⃣ Vështirësia dhe Numri i Pyetjeve</h2>
              
              {/* Difficulty */}
              <div className="mb-6">
                <label className="block text-lg font-semibold mb-3">Vështirësia:</label>
                <div className="grid grid-cols-3 gap-4">
                  {difficulties.map(diff => (
                    <Button
                      key={diff.id}
                      variant={difficulty === diff.id ? "default" : "outline"}
                      className={`h-20 text-xl ${
                        difficulty === diff.id ? `${diff.color} hover:opacity-90 text-white` : ''
                      }`}
                      onClick={() => setDifficulty(diff.id)}
                    >
                      <span className="text-3xl mr-2">{diff.emoji}</span>
                      {diff.name_sq}
                    </Button>
                  ))}
                </div>
              </div>

              {/* Question Count */}
              <div className="mb-6">
                <label className="block text-lg font-semibold mb-3">
                  Numri i Pyetjeve: {questionCount}
                </label>
                <input
                  type="range"
                  min="3"
                  max="15"
                  value={questionCount}
                  onChange={(e) => setQuestionCount(parseInt(e.target.value))}
                  className="w-full h-3 bg-gray-200 rounded-lg appearance-none cursor-pointer"
                />
                <div className="flex justify-between text-sm text-gray-600 mt-1">
                  <span>3 pyetje</span>
                  <span>15 pyetje</span>
                </div>
              </div>

              {/* Generate Button */}
              <Button
                onClick={handleGenerateQuiz}
                disabled={generating}
                className="w-full h-16 text-2xl font-black bg-gradient-to-r from-purple-600 via-pink-600 to-blue-600 hover:from-purple-700 hover:via-pink-700 hover:to-blue-700"
              >
                <Sparkles className="w-6 h-6 mr-3" />
                {generating ? "Duke krijuar..." : "Krijo Kuiz me AI! ✨"}
              </Button>
            </div>
          )}
        </div>
      </div>
    );
  }

  // Step 2: Generating
  if (step === 2) {
    return (
      <div className="min-h-screen bg-gradient-to-br from-purple-600 via-pink-600 to-blue-600 flex items-center justify-center">
        <Card className="max-w-2xl w-full bg-white/95 backdrop-blur shadow-2xl">
          <CardContent className="text-center py-16">
            <div className="text-8xl mb-6 animate-bounce">🤖</div>
            <h2 className="text-4xl font-black mb-4">AI po krijon kuizin tuaj...</h2>
            <div className="flex justify-center gap-2 mb-6">
              <div className="w-3 h-3 bg-purple-600 rounded-full animate-ping"></div>
              <div className="w-3 h-3 bg-pink-600 rounded-full animate-ping" style={{animationDelay: '0.2s'}}></div>
              <div className="w-3 h-3 bg-blue-600 rounded-full animate-ping" style={{animationDelay: '0.4s'}}></div>
            </div>
            <p className="text-xl text-gray-600">
              Duke analizuar temën dhe krijuar pyetje personalizuara...
            </p>
          </CardContent>
        </Card>
      </div>
    );
  }

  // Step 3: Ready
  return (
    <div className="min-h-screen bg-gradient-to-br from-green-600 via-teal-600 to-blue-600 flex items-center justify-center p-4">
      <Card className="max-w-2xl w-full bg-white shadow-2xl">
        <CardContent className="text-center py-16">
          <div className="text-9xl mb-6">🎉</div>
          <h2 className="text-5xl font-black mb-4 text-green-600">Kuizi është Gati!</h2>
          <p className="text-2xl text-gray-700 mb-8">
            {questionCount} pyetje të personalizuara për ju
          </p>
          
          <div className="flex flex-col gap-4">
            <Button
              onClick={handleStartQuiz}
              className="h-20 text-2xl font-black bg-gradient-to-r from-green-500 to-teal-500 hover:from-green-600 hover:to-teal-600"
            >
              <Zap className="w-6 h-6 mr-3" />
              Fillo Kuizin Tani! 🚀
            </Button>
            
            <Button
              onClick={() => {
                setStep(1);
                setSelectedSubject("");
                setSelectedTopic("");
                setGeneratedQuizId(null);
              }}
              variant="outline"
              className="h-16 text-xl font-bold"
            >
              Krijo Një Kuiz Tjetër
            </Button>
          </div>
        </CardContent>
      </Card>
    </div>
  );
}
