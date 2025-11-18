import React, { useState } from "react";
import { useNavigate } from "react-router-dom";
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from "../components/ui/card";
import { Button } from "../components/ui/button";
import { 
  Sparkles, ArrowLeft, Loader2, CheckCircle2, 
  BookOpen, GraduationCap, Brain, Zap
} from "lucide-react";
import { toast } from "sonner";

const BACKEND_URL = process.env.REACT_APP_BACKEND_URL || "https://learning-platform-23.preview.emergentagent.com";

export default function AIQuizGenerator() {
  const navigate = useNavigate();
  const [generating, setGenerating] = useState(false);
  const [generatedQuiz, setGeneratedQuiz] = useState(null);
  
  const [formData, setFormData] = useState({
    subject: "Math",
    grade: 4,
    topic: "",
    difficulty: "medium",
    num_questions: 5,
    language: "sq"
  });

  const subjects = [
    { value: "Math", label_sq: "Matematikë", label_en: "Mathematics", icon: "🔢" },
    { value: "Science", label_sq: "Shkencë", label_en: "Science", icon: "🔬" },
    { value: "Albanian", label_sq: "Gjuhë Shqipe", label_en: "Albanian Language", icon: "📚" },
    { value: "Culture", label_sq: "Kulturë", label_en: "Culture", icon: "🏛️" },
    { value: "Technology", label_sq: "Teknologji", label_en: "Technology", icon: "💻" }
  ];

  const difficulties = [
    { value: "easy", label_sq: "E Lehtë", label_en: "Easy", color: "green" },
    { value: "medium", label_sq: "Mesatare", label_en: "Medium", color: "blue" },
    { value: "hard", label_sq: "E Vështirë", label_en: "Hard", color: "orange" },
    { value: "expert", label_sq: "Ekspert", label_en: "Expert", color: "red" }
  ];

  const topicSuggestions = {
    "Math": ["Mbledhje dhe Zbritje", "Shumëzim dhe Pjesëtim", "Thyesat", "Gjeometri", "Matjet"],
    "Science": ["Trupi i Njeriut", "Bimët", "Kafshët", "Fizikë", "Kimia"],
    "Albanian": ["Gramatikë", "Lexim", "Shkrim", "Fjalor", "Letërsi"],
    "Culture": ["Histori Shqiptare", "Figura të Shquara", "Traditat", "Arti"],
    "Technology": ["Programimi Bazik", "Internet", "Sigurie Online", "Robotika"]
  };

  const handleGenerate = async () => {
    if (!formData.topic.trim()) {
      toast.error("Ju lutemi shkruani një temë!");
      return;
    }

    setGenerating(true);
    setGeneratedQuiz(null);

    try {
      const response = await fetch(
        `${BACKEND_URL}/api/generate-ai-quiz?subject=${formData.subject}&grade=${formData.grade}&topic=${encodeURIComponent(formData.topic)}&difficulty=${formData.difficulty}&num_questions=${formData.num_questions}&language=${formData.language}`,
        { method: 'POST' }
      );

      if (!response.ok) {
        throw new Error('Failed to generate quiz');
      }

      const data = await response.json();
      setGeneratedQuiz(data.quiz);
      toast.success("Kuizi u gjenerua me sukses! 🎉");
      
    } catch (error) {
      console.error("Error generating quiz:", error);
      toast.error("Gabim në gjenerimin e kuizit. Ju lutemi provoni përsëri.");
    } finally {
      setGenerating(false);
    }
  };

  const handleStartQuiz = () => {
    if (generatedQuiz && generatedQuiz.quiz_id) {
      navigate(`/quiz/${generatedQuiz.quiz_id}?userId=demo-student-1`);
    }
  };

  return (
    <div className="min-h-screen bg-gradient-to-br from-purple-50 via-blue-50 to-cyan-50">
      {/* Header */}
      <div className="bg-gradient-to-r from-purple-600 via-blue-600 to-cyan-600 text-white">
        <div className="container mx-auto px-4 py-12">
          <Button
            variant="ghost"
            onClick={() => navigate(-1)}
            className="text-white hover:bg-white/10 mb-4"
          >
            <ArrowLeft className="w-5 h-5 mr-2" />
            Kthehu
          </Button>
          <div className="flex items-center gap-3 mb-4">
            <Sparkles className="w-12 h-12" />
            <h1 className="text-4xl font-bold" style={{fontFamily: 'Fredoka'}}>
              Gjenerator Kuizesh me AI
            </h1>
          </div>
          <p className="text-xl text-white/90">
            Krijo kuize të personalizuara me teknologji AI - GPT-4o 🤖
          </p>
        </div>
      </div>

      <div className="container mx-auto px-4 py-12">
        <div className="max-w-4xl mx-auto">
          <div className="grid grid-cols-1 lg:grid-cols-2 gap-8">
            {/* Form */}
            <Card>
              <CardHeader>
                <CardTitle className="flex items-center gap-2">
                  <Brain className="w-5 h-5 text-purple-600" />
                  Konfigurim Kuizi
                </CardTitle>
                <CardDescription>
                  Përzgjidh parametrat për kuizin tënd të personalizuar
                </CardDescription>
              </CardHeader>
              <CardContent className="space-y-6">
                {/* Subject */}
                <div>
                  <label className="block text-sm font-semibold mb-3">Lënda</label>
                  <div className="grid grid-cols-2 gap-3">
                    {subjects.map(subject => (
                      <button
                        key={subject.value}
                        onClick={() => setFormData({...formData, subject: subject.value, topic: ""})}
                        className={`p-4 border-2 rounded-lg transition hover:shadow-md ${
                          formData.subject === subject.value
                            ? 'border-purple-500 bg-purple-50'
                            : 'border-gray-200 hover:border-purple-300'
                        }`}
                      >
                        <div className="text-3xl mb-2">{subject.icon}</div>
                        <div className="font-semibold text-sm">{subject.label_sq}</div>
                      </button>
                    ))}
                  </div>
                </div>

                {/* Grade */}
                <div>
                  <label className="block text-sm font-semibold mb-3">Klasa</label>
                  <div className="flex gap-2 flex-wrap">
                    {[1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12].map(grade => (
                      <button
                        key={grade}
                        onClick={() => setFormData({...formData, grade})}
                        className={`px-4 py-2 rounded-lg font-semibold transition ${
                          formData.grade === grade
                            ? 'bg-purple-600 text-white'
                            : 'bg-gray-100 hover:bg-gray-200'
                        }`}
                      >
                        {grade}
                      </button>
                    ))}
                  </div>
                </div>

                {/* Topic Suggestions */}
                {topicSuggestions[formData.subject] && (
                  <div>
                    <label className="block text-sm font-semibold mb-3">Tema të Sugjeruara</label>
                    <div className="flex gap-2 flex-wrap">
                      {topicSuggestions[formData.subject].map(topic => (
                        <button
                          key={topic}
                          onClick={() => setFormData({...formData, topic})}
                          className={`px-3 py-1 text-sm rounded-full transition ${
                            formData.topic === topic
                              ? 'bg-purple-600 text-white'
                              : 'bg-gray-100 hover:bg-gray-200'
                          }`}
                        >
                          {topic}
                        </button>
                      ))}
                    </div>
                  </div>
                )}

                {/* Custom Topic */}
                <div>
                  <label className="block text-sm font-semibold mb-2">Ose Shkruaj Temën Tënde</label>
                  <input
                    type="text"
                    value={formData.topic}
                    onChange={(e) => setFormData({...formData, topic: e.target.value})}
                    placeholder="p.sh. Mbledhja e numrave deri në 100"
                    className="w-full px-4 py-2 border-2 border-gray-200 rounded-lg focus:border-purple-500 focus:outline-none"
                  />
                </div>

                {/* Difficulty */}
                <div>
                  <label className="block text-sm font-semibold mb-3">Vështirësia</label>
                  <div className="grid grid-cols-2 gap-3">
                    {difficulties.map(diff => (
                      <button
                        key={diff.value}
                        onClick={() => setFormData({...formData, difficulty: diff.value})}
                        className={`p-3 border-2 rounded-lg transition ${
                          formData.difficulty === diff.value
                            ? `border-${diff.color}-500 bg-${diff.color}-50`
                            : 'border-gray-200 hover:border-gray-300'
                        }`}
                      >
                        <div className="font-semibold">{diff.label_sq}</div>
                      </button>
                    ))}
                  </div>
                </div>

                {/* Number of Questions */}
                <div>
                  <label className="block text-sm font-semibold mb-2">Numri i Pyetjeve</label>
                  <div className="flex gap-2">
                    {[3, 5, 7, 10].map(num => (
                      <button
                        key={num}
                        onClick={() => setFormData({...formData, num_questions: num})}
                        className={`flex-1 py-2 rounded-lg font-semibold transition ${
                          formData.num_questions === num
                            ? 'bg-purple-600 text-white'
                            : 'bg-gray-100 hover:bg-gray-200'
                        }`}
                      >
                        {num}
                      </button>
                    ))}
                  </div>
                </div>

                {/* Generate Button */}
                <Button
                  onClick={handleGenerate}
                  disabled={generating || !formData.topic.trim()}
                  className="w-full py-6 text-lg bg-gradient-to-r from-purple-600 to-blue-600 hover:from-purple-700 hover:to-blue-700"
                >
                  {generating ? (
                    <>
                      <Loader2 className="w-5 h-5 mr-2 animate-spin" />
                      Po Gjenerohet me AI...
                    </>
                  ) : (
                    <>
                      <Sparkles className="w-5 h-5 mr-2" />
                      Gjeneroni Kuizin me AI
                    </>
                  )}
                </Button>
              </CardContent>
            </Card>

            {/* Result */}
            <div>
              {!generatedQuiz && !generating && (
                <Card className="bg-gradient-to-br from-purple-50 to-blue-50 border-2 border-dashed border-purple-300">
                  <CardContent className="pt-16 pb-16 text-center">
                    <div className="text-6xl mb-4">🤖</div>
                    <h3 className="text-xl font-bold mb-2">Gati për të krijuar!</h3>
                    <p className="text-gray-600">
                      Plotëso formën dhe kliko "Gjeneroni Kuizin me AI" për të filluar
                    </p>
                  </CardContent>
                </Card>
              )}

              {generating && (
                <Card className="bg-gradient-to-br from-purple-100 to-blue-100">
                  <CardContent className="pt-16 pb-16 text-center">
                    <Loader2 className="w-16 h-16 mx-auto mb-4 text-purple-600 animate-spin" />
                    <h3 className="text-xl font-bold mb-2">AI po punon...</h3>
                    <p className="text-gray-600 mb-4">
                      Duke gjeneruar {formData.num_questions} pyetje për {formData.topic}
                    </p>
                    <div className="flex items-center justify-center gap-2 text-sm text-gray-500">
                      <Brain className="w-4 h-4" />
                      <span>Powered by GPT-4o</span>
                    </div>
                  </CardContent>
                </Card>
              )}

              {generatedQuiz && (
                <Card className="bg-gradient-to-br from-green-50 to-emerald-50 border-2 border-green-300">
                  <CardHeader>
                    <CardTitle className="flex items-center gap-2 text-green-700">
                      <CheckCircle2 className="w-6 h-6" />
                      Kuizi u Gjenerua!
                    </CardTitle>
                    <CardDescription className="text-green-600">
                      AI krijoi {generatedQuiz.questions?.length || 0} pyetje të personalizuara për ty
                    </CardDescription>
                  </CardHeader>
                  <CardContent className="space-y-4">
                    <div className="bg-white p-4 rounded-lg">
                      <div className="flex items-center gap-2 mb-2">
                        <BookOpen className="w-5 h-5 text-purple-600" />
                        <span className="font-semibold">Titulli:</span>
                      </div>
                      <p className="text-lg">{generatedQuiz.title_sq}</p>
                    </div>

                    <div className="grid grid-cols-2 gap-3">
                      <div className="bg-white p-3 rounded-lg text-center">
                        <div className="text-2xl font-bold text-purple-600">
                          {generatedQuiz.questions?.length || 0}
                        </div>
                        <div className="text-sm text-gray-600">Pyetje</div>
                      </div>
                      <div className="bg-white p-3 rounded-lg text-center">
                        <div className="text-2xl font-bold text-blue-600 capitalize">
                          {generatedQuiz.difficulty}
                        </div>
                        <div className="text-sm text-gray-600">Vështirësi</div>
                      </div>
                    </div>

                    <div className="space-y-2">
                      <Button
                        onClick={handleStartQuiz}
                        className="w-full py-6 text-lg bg-gradient-to-r from-green-600 to-emerald-600 hover:from-green-700 hover:to-emerald-700"
                      >
                        <Zap className="w-5 h-5 mr-2" />
                        Fillo Kuizin Tani!
                      </Button>
                      <Button
                        onClick={() => {
                          setGeneratedQuiz(null);
                          setFormData({...formData, topic: ""});
                        }}
                        variant="outline"
                        className="w-full"
                      >
                        Gjeneroni një Tjetër
                      </Button>
                    </div>

                    <div className="text-xs text-center text-gray-500 pt-4 border-t">
                      <Brain className="w-4 h-4 inline mr-1" />
                      Gjeneruar me GPT-4o - {new Date(generatedQuiz.generated_at).toLocaleString('sq-AL')}
                    </div>
                  </CardContent>
                </Card>
              )}
            </div>
          </div>

          {/* Info Cards */}
          <div className="grid grid-cols-1 md:grid-cols-3 gap-6 mt-12">
            <Card>
              <CardContent className="pt-6 text-center">
                <div className="text-4xl mb-3">🎯</div>
                <h4 className="font-bold mb-2">I Personalizuar</h4>
                <p className="text-sm text-gray-600">
                  Kuize të krijuara sipas nivelit dhe nevojave të tua
                </p>
              </CardContent>
            </Card>
            <Card>
              <CardContent className="pt-6 text-center">
                <div className="text-4xl mb-3">🚀</div>
                <h4 className="font-bold mb-2">I Shpejtë</h4>
                <p className="text-sm text-gray-600">
                  AI gjeneron kuize në disa sekonda
                </p>
              </CardContent>
            </Card>
            <Card>
              <CardContent className="pt-6 text-center">
                <div className="text-4xl mb-3">📚</div>
                <h4 className="font-bold mb-2">Sipas Kurrikulës</h4>
                <p className="text-sm text-gray-600">
                  Të gjitha pyetjet ndjekin programin MASR
                </p>
              </CardContent>
            </Card>
          </div>
        </div>
      </div>
    </div>
  );
}
