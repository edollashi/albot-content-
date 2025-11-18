import React, { useState, useEffect } from "react";
import { useNavigate, useSearchParams } from "react-router-dom";
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from "../components/ui/card";
import { Button } from "../components/ui/button";
import { 
  Brain, TrendingUp, Award, Target, Zap, BookOpen,
  Star, Trophy, Flame, ChevronRight, Sparkles, Clock,
  BarChart3, CheckCircle2, AlertCircle
} from "lucide-react";

const BACKEND_URL = process.env.REACT_APP_BACKEND_URL || "https://learning-platform-23.preview.emergentagent.com";

export default function AdaptiveDashboard() {
  const navigate = useNavigate();
  const [searchParams] = useSearchParams();
  const userId = searchParams.get("userId") || "demo-student-1";
  
  const [loading, setLoading] = useState(true);
  const [recommendations, setRecommendations] = useState(null);
  const [masteryData, setMasteryData] = useState(null);
  const [rewards, setRewards] = useState(null);
  const [nextQuiz, setNextQuiz] = useState(null);

  useEffect(() => {
    loadAdaptiveData();
  }, [userId]);

  const loadAdaptiveData = async () => {
    try {
      setLoading(true);
      
      // Load all adaptive learning data
      const [recsRes, masteryRes, rewardsRes] = await Promise.all([
        fetch(`${BACKEND_URL}/api/adaptive-recommendations/${userId}`),
        fetch(`${BACKEND_URL}/api/mastery-progress/${userId}`),
        fetch(`${BACKEND_URL}/api/rewards/${userId}`)
      ]);

      if (recsRes.ok) {
        const recsData = await recsRes.json();
        setRecommendations(recsData.recommendations);
      }

      if (masteryRes.ok) {
        const masteryResult = await masteryRes.json();
        setMasteryData(masteryResult);
      }

      if (rewardsRes.ok) {
        const rewardsResult = await rewardsRes.json();
        setRewards(rewardsResult);
      }

      setLoading(false);
    } catch (error) {
      console.error("Error loading adaptive data:", error);
      setLoading(false);
    }
  };

  const handleStartAdaptiveQuiz = async () => {
    try {
      const response = await fetch(
        `${BACKEND_URL}/api/get-next-adaptive-quiz/${userId}?generate_new=true`,
        { method: 'POST' }
      );
      
      if (response.ok) {
        const data = await response.json();
        if (data.quiz && data.quiz.quiz_id) {
          // Navigate to quiz
          navigate(`/quiz/${data.quiz.quiz_id}?userId=${userId}`);
        }
      }
    } catch (error) {
      console.error("Error getting next quiz:", error);
    }
  };

  const getMasteryColor = (status) => {
    switch (status) {
      case "Mastered": return "text-yellow-600 bg-yellow-50 border-yellow-200";
      case "Proficient": return "text-blue-600 bg-blue-50 border-blue-200";
      case "Developing": return "text-green-600 bg-green-50 border-green-200";
      default: return "text-gray-600 bg-gray-50 border-gray-200";
    }
  };

  if (loading) {
    return (
      <div className="min-h-screen flex items-center justify-center">
        <div className="text-center">
          <div className="animate-spin rounded-full h-12 w-12 border-b-2 border-blue-600 mx-auto mb-4"></div>
          <p className="text-gray-600">Duke ngarkuar...</p>
        </div>
      </div>
    );
  }

  return (
    <div className="min-h-screen bg-gradient-to-br from-blue-50 via-purple-50 to-pink-50">
      {/* Header */}
      <div className="bg-gradient-to-r from-blue-600 via-purple-600 to-pink-600 text-white">
        <div className="container mx-auto px-4 py-12">
          <div className="flex items-center gap-3 mb-4">
            <Brain className="w-12 h-12" />
            <h1 className="text-4xl font-bold" style={{fontFamily: 'Fredoka'}}>
              Mësimi Adaptiv
            </h1>
          </div>
          <p className="text-xl text-white/90">
            Mësim i personalizuar bazuar në performancën tënde - si Atom Learning!
          </p>
        </div>
      </div>

      <div className="container mx-auto px-4 py-8">
        {/* Quick Stats */}
        <div className="grid grid-cols-1 md:grid-cols-4 gap-4 mb-8">
          <Card className="bg-gradient-to-br from-yellow-50 to-orange-50 border-2 border-yellow-200">
            <CardContent className="pt-6">
              <div className="flex items-center justify-between">
                <div>
                  <p className="text-sm text-gray-600 mb-1">Niveli Juaj</p>
                  <p className="text-2xl font-bold text-yellow-600">
                    {recommendations?.current_level?.toUpperCase() || "MEDIUM"}
                  </p>
                </div>
                <Target className="w-12 h-12 text-yellow-600 opacity-50" />
              </div>
            </CardContent>
          </Card>

          <Card className="bg-gradient-to-br from-green-50 to-emerald-50 border-2 border-green-200">
            <CardContent className="pt-6">
              <div className="flex items-center justify-between">
                <div>
                  <p className="text-sm text-gray-600 mb-1">Monedha</p>
                  <p className="text-2xl font-bold text-green-600">
                    {rewards?.total_coins || 0} 🪙
                  </p>
                </div>
                <Award className="w-12 h-12 text-green-600 opacity-50" />
              </div>
            </CardContent>
          </Card>

          <Card className="bg-gradient-to-br from-blue-50 to-cyan-50 border-2 border-blue-200">
            <CardContent className="pt-6">
              <div className="flex items-center justify-between">
                <div>
                  <p className="text-sm text-gray-600 mb-1">Tema të Zotëruara</p>
                  <p className="text-2xl font-bold text-blue-600">
                    {masteryData?.topics_mastery ? 
                      Object.values(masteryData.topics_mastery).filter(m => m.status === "Mastered").length : 0}
                  </p>
                </div>
                <Trophy className="w-12 h-12 text-blue-600 opacity-50" />
              </div>
            </CardContent>
          </Card>

          <Card className="bg-gradient-to-br from-red-50 to-orange-50 border-2 border-red-200">
            <CardContent className="pt-6">
              <div className="flex items-center justify-between">
                <div>
                  <p className="text-sm text-gray-600 mb-1">Streak</p>
                  <p className="text-2xl font-bold text-red-600">
                    {rewards?.streak_days || 0} ditë
                  </p>
                </div>
                <Flame className="w-12 h-12 text-red-600 opacity-50" />
              </div>
            </CardContent>
          </Card>
        </div>

        {/* Start Next Quiz CTA */}
        <Card className="mb-8 bg-gradient-to-r from-purple-600 to-blue-600 text-white border-0">
          <CardContent className="pt-6">
            <div className="flex items-center justify-between">
              <div className="flex-1">
                <h3 className="text-2xl font-bold mb-2">🚀 Gati për Sfidën e Radhës?</h3>
                <p className="text-white/90 mb-4">
                  Zgjidh mënyrën: Kuiz adaptiv automatik ose krijo kuizin tënd me AI!
                </p>
                <div className="flex gap-3">
                  <Button 
                    size="lg" 
                    variant="secondary"
                    onClick={handleStartAdaptiveQuiz}
                    className="font-bold"
                  >
                    <Zap className="w-5 h-5 mr-2" />
                    Kuiz Adaptiv
                    <ChevronRight className="w-5 h-5 ml-2" />
                  </Button>
                  <Button 
                    size="lg" 
                    variant="outline"
                    onClick={() => navigate('/ai-quiz')}
                    className="font-bold bg-white/10 hover:bg-white/20 text-white border-white/30"
                  >
                    <Sparkles className="w-5 h-5 mr-2" />
                    Gjeneroni me AI
                  </Button>
                </div>
              </div>
              <Sparkles className="w-24 h-24 opacity-30 hidden lg:block" />
            </div>
          </CardContent>
        </Card>

        <div className="grid grid-cols-1 lg:grid-cols-3 gap-8">
          {/* Left Column: Recommendations */}
          <div className="lg:col-span-2 space-y-6">
            {/* Overall Mastery */}
            {masteryData?.overall_mastery && (
              <Card>
                <CardHeader>
                  <CardTitle className="flex items-center gap-2">
                    <BarChart3 className="w-5 h-5 text-purple-600" />
                    Përparimi i Përgjithshëm
                  </CardTitle>
                </CardHeader>
                <CardContent>
                  <div className="flex items-center gap-4 mb-4">
                    <div className="text-6xl">{masteryData.overall_mastery.emoji}</div>
                    <div className="flex-1">
                      <div className="flex items-center justify-between mb-2">
                        <span className="font-semibold text-lg">
                          {masteryData.overall_mastery.status}
                        </span>
                        <span className="text-2xl font-bold text-purple-600">
                          {Math.round(masteryData.overall_mastery.level)}%
                        </span>
                      </div>
                      <div className="w-full bg-gray-200 rounded-full h-4 overflow-hidden">
                        <div 
                          className="bg-gradient-to-r from-purple-500 to-blue-500 h-full transition-all duration-500"
                          style={{ width: `${masteryData.overall_mastery.level}%` }}
                        ></div>
                      </div>
                    </div>
                  </div>
                  <p className="text-sm text-gray-600">
                    Vazhdo kështu! Jeni duke bërë progres të shkëlqyer në {masteryData.total_topics} tema.
                  </p>
                </CardContent>
              </Card>
            )}

            {/* Strengths */}
            {recommendations?.strength_areas && recommendations.strength_areas.length > 0 && (
              <Card>
                <CardHeader>
                  <CardTitle className="flex items-center gap-2">
                    <Star className="w-5 h-5 text-green-600" />
                    Fushat e Forta 💪
                  </CardTitle>
                  <CardDescription>Temat ku je i shkëlqyer!</CardDescription>
                </CardHeader>
                <CardContent>
                  <div className="space-y-3">
                    {recommendations.strength_areas.map((area, idx) => (
                      <div key={idx} className="flex items-center justify-between p-3 bg-green-50 border border-green-200 rounded-lg">
                        <div className="flex items-center gap-3">
                          <CheckCircle2 className="w-5 h-5 text-green-600" />
                          <div>
                            <div className="font-semibold">{area.topic}</div>
                            <div className="text-sm text-gray-600">{area.message}</div>
                          </div>
                        </div>
                        <div className="text-xl font-bold text-green-600">
                          {Math.round(area.score)}%
                        </div>
                      </div>
                    ))}
                  </div>
                </CardContent>
              </Card>
            )}

            {/* Areas for Improvement */}
            {recommendations?.improvement_areas && recommendations.improvement_areas.length > 0 && (
              <Card>
                <CardHeader>
                  <CardTitle className="flex items-center gap-2">
                    <TrendingUp className="w-5 h-5 text-orange-600" />
                    Fusha për Përmirësim 📈
                  </CardTitle>
                  <CardDescription>Fokusohuni në këto për progres më të shpejtë</CardDescription>
                </CardHeader>
                <CardContent>
                  <div className="space-y-4">
                    {recommendations.improvement_areas.map((area, idx) => (
                      <div key={idx} className="p-4 bg-orange-50 border border-orange-200 rounded-lg">
                        <div className="flex items-start gap-3 mb-3">
                          <AlertCircle className="w-5 h-5 text-orange-600 mt-1" />
                          <div className="flex-1">
                            <div className="font-semibold text-lg mb-1">{area.topic}</div>
                            <div className="text-sm text-gray-600 mb-2">{area.message}</div>
                            <div className="text-sm font-semibold text-orange-600">
                              Rezultati: {Math.round(area.score)}%
                            </div>
                          </div>
                        </div>
                        <div className="pl-8">
                          <p className="text-sm font-semibold mb-2">Veprime të Rekomanduara:</p>
                          <ul className="space-y-1">
                            {area.suggested_actions?.map((action, actionIdx) => (
                              <li key={actionIdx} className="text-sm text-gray-700 flex items-start gap-2">
                                <span className="text-orange-500 mt-1">•</span>
                                <span>{action}</span>
                              </li>
                            ))}
                          </ul>
                        </div>
                      </div>
                    ))}
                  </div>
                </CardContent>
              </Card>
            )}

            {/* Topics Mastery */}
            {masteryData?.topics_mastery && Object.keys(masteryData.topics_mastery).length > 0 && (
              <Card>
                <CardHeader>
                  <CardTitle className="flex items-center gap-2">
                    <BookOpen className="w-5 h-5 text-blue-600" />
                    Zotërimi i Temave
                  </CardTitle>
                  <CardDescription>Progres në çdo temë që ke studiuar</CardDescription>
                </CardHeader>
                <CardContent>
                  <div className="space-y-3">
                    {Object.entries(masteryData.topics_mastery).map(([topic, mastery], idx) => (
                      <div key={idx} className={`p-4 border-2 rounded-lg ${getMasteryColor(mastery.status)}`}>
                        <div className="flex items-center justify-between mb-2">
                          <div className="flex items-center gap-2">
                            <span className="text-2xl">{mastery.emoji}</span>
                            <span className="font-semibold">{topic}</span>
                          </div>
                          <span className={`text-sm font-bold px-3 py-1 rounded-full ${getMasteryColor(mastery.status)}`}>
                            {mastery.status}
                          </span>
                        </div>
                        <div className="w-full bg-gray-200 rounded-full h-2 overflow-hidden">
                          <div 
                            className="bg-current h-full transition-all duration-500"
                            style={{ width: `${mastery.level}%` }}
                          ></div>
                        </div>
                        <div className="text-right text-sm font-semibold mt-1">
                          {Math.round(mastery.level)}%
                        </div>
                      </div>
                    ))}
                  </div>
                </CardContent>
              </Card>
            )}
          </div>

          {/* Right Column: Practice & Rewards */}
          <div className="space-y-6">
            {/* Practice Time */}
            {recommendations?.practice_time && (
              <Card className="bg-gradient-to-br from-blue-50 to-cyan-50">
                <CardHeader>
                  <CardTitle className="flex items-center gap-2">
                    <Clock className="w-5 h-5 text-blue-600" />
                    Kohë Praktike
                  </CardTitle>
                </CardHeader>
                <CardContent>
                  <div className="text-center mb-4">
                    <div className="text-4xl font-bold text-blue-600 mb-2">
                      {recommendations.practice_time.daily_minutes} min
                    </div>
                    <p className="text-sm text-gray-600">Çdo ditë</p>
                  </div>
                  <div className="text-center mb-4">
                    <div className="text-2xl font-bold text-blue-600 mb-2">
                      {recommendations.practice_time.weekly_sessions} sesione
                    </div>
                    <p className="text-sm text-gray-600">Çdo javë</p>
                  </div>
                  <p className="text-sm text-center text-gray-700 bg-white p-3 rounded-lg">
                    {recommendations.practice_time.message}
                  </p>
                </CardContent>
              </Card>
            )}

            {/* Available Rewards */}
            {rewards && (
              <Card>
                <CardHeader>
                  <CardTitle className="flex items-center gap-2">
                    <Award className="w-5 h-5 text-yellow-600" />
                    Shpërblimet 🎁
                  </CardTitle>
                  <CardDescription>
                    Monedhat e tua: <span className="font-bold text-yellow-600">{rewards.total_coins} 🪙</span>
                  </CardDescription>
                </CardHeader>
                <CardContent>
                  <div className="space-y-2 max-h-96 overflow-y-auto">
                    {rewards.available_rewards?.slice(0, 6).map((reward, idx) => (
                      <div 
                        key={idx} 
                        className="flex items-center justify-between p-3 border rounded-lg hover:bg-gray-50 cursor-pointer"
                      >
                        <div className="flex items-center gap-2">
                          <span className="text-2xl">{reward.emoji}</span>
                          <div>
                            <div className="font-semibold text-sm">{reward.name}</div>
                            <div className="text-xs text-gray-600">{reward.cost} 🪙</div>
                          </div>
                        </div>
                        <Button size="sm" variant="outline" disabled={rewards.total_coins < reward.cost}>
                          Blerë
                        </Button>
                      </div>
                    ))}
                  </div>
                </CardContent>
              </Card>
            )}
          </div>
        </div>
      </div>
    </div>
  );
}
