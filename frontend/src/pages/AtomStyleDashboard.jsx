import { useState } from "react";
import { useNavigate } from "react-router-dom";
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from "../components/ui/card";
import { Button } from "../components/ui/button";
import { Progress } from "../components/ui/progress";
import { 
  TrendingUp, Award, Target, Clock, Brain, Zap,
  BookOpen, CheckCircle, Star, Trophy, Flame,
  BarChart3, Medal, Rocket, ChevronRight
} from "lucide-react";

export default function AtomStyleDashboard() {
  const navigate = useNavigate();
  
  // Demo data in Atom Learning style
  const studentData = {
    name: "Andi",
    level: "Proficient",
    totalCoins: 1250,
    streak: 12,
    overallProgress: 67,
    weeklyGoal: 5,
    completedThisWeek: 4
  };

  const subjectProgress = [
    { 
      subject: "Matematikë", 
      mastery: 85, 
      status: "Mastered",
      icon: "🔢",
      badge: "gold",
      quizzesCompleted: 28,
      totalQuizzes: 30,
      recentScore: 92,
      trend: "up"
    },
    { 
      subject: "Shkencë", 
      mastery: 72, 
      status: "Proficient",
      icon: "🔬",
      badge: "silver",
      quizzesCompleted: 18,
      totalQuizzes: 25,
      recentScore: 78,
      trend: "up"
    },
    { 
      subject: "Gjuha Shqipe", 
      mastery: 68, 
      status: "Developing",
      icon: "📖",
      badge: "bronze",
      quizzesCompleted: 15,
      totalQuizzes: 25,
      recentScore: 71,
      trend: "stable"
    },
    { 
      subject: "Kulturë", 
      mastery: 91, 
      status: "Mastered",
      icon: "🎭",
      badge: "gold",
      quizzesCompleted: 10,
      totalQuizzes: 10,
      recentScore: 95,
      trend: "up"
    }
  ];

  const recommendedPractice = [
    {
      title: "Thyesat - Niveli Medium",
      subject: "Matematikë",
      duration: "15 min",
      coins: 25,
      difficulty: "medium",
      reason: "Based on your recent performance"
    },
    {
      title: "Cikli i Ujit - Avancuar",
      subject: "Shkencë",
      duration: "20 min",
      coins: 30,
      difficulty: "hard",
      reason: "Challenge yourself!"
    },
    {
      title: "Folja - Kohët",
      subject: "Gjuha Shqipe",
      duration: "12 min",
      coins: 20,
      difficulty: "easy",
      reason: "Strengthen your foundation"
    }
  ];

  const recentAchievements = [
    { icon: "🏆", title: "Perfect Score", description: "100% në Kulturë", date: "Sot" },
    { icon: "🔥", title: "12 Ditë Radhazi", description: "Vazhdoje kështu!", date: "Sot" },
    { icon: "⭐", title: "Mastered Topic", description: "Numrat e Mëdhenj", date: "Dje" },
    { icon: "🎯", title: "Weekly Goal", description: "4/5 kuize", date: "Këtë javë" }
  ];

  const getBadgeColor = (badge) => {
    switch(badge) {
      case "gold": return "bg-yellow-400 text-yellow-900";
      case "silver": return "bg-gray-300 text-gray-700";
      case "bronze": return "bg-orange-400 text-orange-900";
      default: return "bg-gray-200 text-gray-600";
    }
  };

  const getTrendIcon = (trend) => {
    if (trend === "up") return <TrendingUp className="w-4 h-4 text-green-600" />;
    if (trend === "down") return <TrendingUp className="w-4 h-4 text-red-600 rotate-180" />;
    return <div className="w-4 h-4 bg-gray-400 rounded-full" />;
  };

  return (
    <div className="min-h-screen bg-gradient-to-br from-blue-50 via-purple-50 to-pink-50">
      {/* Header */}
      <div className="bg-white border-b shadow-sm">
        <div className="container mx-auto px-4 py-4">
          <div className="flex items-center justify-between">
            <div>
              <h1 className="text-3xl font-bold" style={{fontFamily: 'Fredoka'}}>
                Mirë se vjen, {studentData.name}! 👋
              </h1>
              <p className="text-gray-600 mt-1">Vazhdo përparimin tënd të shkëlqyer!</p>
            </div>
            <div className="flex items-center gap-4">
              <div className="flex items-center gap-2 bg-gradient-to-r from-yellow-400 to-orange-400 px-4 py-2 rounded-full text-white font-bold shadow-lg">
                <Trophy className="w-5 h-5" />
                {studentData.totalCoins} coins
              </div>
              <div className="flex items-center gap-2 bg-gradient-to-r from-red-500 to-orange-500 px-4 py-2 rounded-full text-white font-bold shadow-lg">
                <Flame className="w-5 h-5" />
                {studentData.streak} ditë
              </div>
            </div>
          </div>
        </div>
      </div>

      <div className="container mx-auto px-4 py-8">
        <div className="grid grid-cols-1 lg:grid-cols-3 gap-6">
          {/* Left Column - Main Content */}
          <div className="lg:col-span-2 space-y-6">
            {/* Weekly Progress */}
            <Card className="border-2 border-blue-200 shadow-lg">
              <CardHeader>
                <CardTitle className="flex items-center gap-2 text-xl">
                  <Target className="w-6 h-6 text-blue-600" />
                  Objektivi Javor
                </CardTitle>
                <CardDescription>
                  {studentData.completedThisWeek}/{studentData.weeklyGoal} kuize të plotësuara
                </CardDescription>
              </CardHeader>
              <CardContent>
                <div className="space-y-3">
                  <Progress value={(studentData.completedThisWeek / studentData.weeklyGoal) * 100} className="h-3" />
                  <div className="flex justify-between text-sm">
                    <span className="text-gray-600">Mbeten {studentData.weeklyGoal - studentData.completedThisWeek} kuize</span>
                    <span className="font-semibold text-blue-600">+100 coins në pritje! 🎁</span>
                  </div>
                </div>
              </CardContent>
            </Card>

            {/* Subject Mastery - Atom Learning Style */}
            <Card>
              <CardHeader>
                <CardTitle className="flex items-center gap-2">
                  <Brain className="w-6 h-6" />
                  Niveli i Zotërimit
                </CardTitle>
                <CardDescription>Përparimi yt në çdo lëndë</CardDescription>
              </CardHeader>
              <CardContent>
                <div className="space-y-4">
                  {subjectProgress.map((item, idx) => (
                    <div key={idx} className="p-4 border-2 rounded-lg hover:shadow-md transition cursor-pointer">
                      <div className="flex items-center justify-between mb-3">
                        <div className="flex items-center gap-3">
                          <div className="text-4xl">{item.icon}</div>
                          <div>
                            <div className="font-bold text-lg">{item.subject}</div>
                            <div className="flex items-center gap-2">
                              <span className="text-sm text-gray-600">{item.quizzesCompleted}/{item.totalQuizzes} kuize</span>
                              {getTrendIcon(item.trend)}
                            </div>
                          </div>
                        </div>
                        <div className="text-right">
                          <div className={`px-3 py-1 rounded-full text-xs font-bold mb-2 ${getBadgeColor(item.badge)}`}>
                            {item.status}
                          </div>
                          <div className="text-2xl font-bold text-gray-800">{item.mastery}%</div>
                        </div>
                      </div>
                      <div className="space-y-2">
                        <Progress value={item.mastery} className="h-2" />
                        <div className="flex justify-between text-xs text-gray-600">
                          <span>Kuizi i fundit: {item.recentScore}%</span>
                          <Button size="sm" variant="ghost" className="h-6 text-xs">
                            Vazhdo <ChevronRight className="w-3 h-3 ml-1" />
                          </Button>
                        </div>
                      </div>
                    </div>
                  ))}
                </div>
              </CardContent>
            </Card>

            {/* Recommended Practice - Adaptive */}
            <Card className="border-2 border-purple-200">
              <CardHeader>
                <CardTitle className="flex items-center gap-2">
                  <Zap className="w-6 h-6 text-purple-600" />
                  Rekomanduar për Ty
                </CardTitle>
                <CardDescription>Kuize të personalizuara bazuar në përformancën tënde</CardDescription>
              </CardHeader>
              <CardContent>
                <div className="space-y-3">
                  {recommendedPractice.map((quiz, idx) => (
                    <div key={idx} className="p-4 border rounded-lg hover:bg-purple-50 transition cursor-pointer">
                      <div className="flex items-center justify-between">
                        <div className="flex-1">
                          <div className="font-semibold text-lg mb-1">{quiz.title}</div>
                          <div className="flex items-center gap-3 text-sm text-gray-600">
                            <span className="flex items-center gap-1">
                              <BookOpen className="w-3 h-3" />
                              {quiz.subject}
                            </span>
                            <span className="flex items-center gap-1">
                              <Clock className="w-3 h-3" />
                              {quiz.duration}
                            </span>
                            <span className={`px-2 py-0.5 rounded-full text-xs font-semibold ${
                              quiz.difficulty === 'hard' ? 'bg-red-100 text-red-700' :
                              quiz.difficulty === 'medium' ? 'bg-yellow-100 text-yellow-700' :
                              'bg-green-100 text-green-700'
                            }`}>
                              {quiz.difficulty === 'hard' ? 'I vështirë' : 
                               quiz.difficulty === 'medium' ? 'Mesatar' : 'I lehtë'}
                            </span>
                          </div>
                          <div className="text-xs text-purple-600 mt-2 italic">{quiz.reason}</div>
                        </div>
                        <div className="text-right ml-4">
                          <div className="text-yellow-600 font-bold mb-2">+{quiz.coins} 🪙</div>
                          <Button size="sm" className="bg-purple-600 hover:bg-purple-700">
                            Fillo
                          </Button>
                        </div>
                      </div>
                    </div>
                  ))}
                </div>
              </CardContent>
            </Card>
          </div>

          {/* Right Column - Stats & Achievements */}
          <div className="space-y-6">
            {/* Overall Progress */}
            <Card className="bg-gradient-to-br from-blue-500 to-purple-600 text-white">
              <CardHeader>
                <CardTitle className="flex items-center gap-2">
                  <Rocket className="w-6 h-6" />
                  Përparimi i Përgjithshëm
                </CardTitle>
              </CardHeader>
              <CardContent>
                <div className="text-center">
                  <div className="text-6xl font-bold mb-2">{studentData.overallProgress}%</div>
                  <div className="text-blue-100 mb-4">Level: {studentData.level}</div>
                  <div className="bg-white/20 rounded-full h-3 mb-2">
                    <div 
                      className="bg-white h-3 rounded-full transition-all"
                      style={{width: `${studentData.overallProgress}%`}}
                    />
                  </div>
                  <div className="text-sm text-blue-100">
                    {100 - studentData.overallProgress}% deri te niveli tjetër!
                  </div>
                </div>
              </CardContent>
            </Card>

            {/* Recent Achievements */}
            <Card>
              <CardHeader>
                <CardTitle className="flex items-center gap-2">
                  <Award className="w-5 h-5" />
                  Arritje të Fundit
                </CardTitle>
              </CardHeader>
              <CardContent>
                <div className="space-y-3">
                  {recentAchievements.map((achievement, idx) => (
                    <div key={idx} className="flex items-start gap-3 p-3 bg-gradient-to-r from-yellow-50 to-orange-50 rounded-lg border border-yellow-200">
                      <div className="text-3xl">{achievement.icon}</div>
                      <div className="flex-1">
                        <div className="font-semibold text-sm">{achievement.title}</div>
                        <div className="text-xs text-gray-600">{achievement.description}</div>
                        <div className="text-xs text-gray-500 mt-1">{achievement.date}</div>
                      </div>
                    </div>
                  ))}
                </div>
              </CardContent>
            </Card>

            {/* Quick Stats */}
            <Card>
              <CardHeader>
                <CardTitle className="flex items-center gap-2">
                  <BarChart3 className="w-5 h-5" />
                  Statistikat e Kësaj Jave
                </CardTitle>
              </CardHeader>
              <CardContent>
                <div className="space-y-4">
                  <div className="flex items-center justify-between">
                    <div className="flex items-center gap-2">
                      <CheckCircle className="w-4 h-4 text-green-600" />
                      <span className="text-sm">Kuize të plotësuara</span>
                    </div>
                    <span className="font-bold">4</span>
                  </div>
                  <div className="flex items-center justify-between">
                    <div className="flex items-center gap-2">
                      <Star className="w-4 h-4 text-yellow-600" />
                      <span className="text-sm">Rezultat mesatar</span>
                    </div>
                    <span className="font-bold">84%</span>
                  </div>
                  <div className="flex items-center justify-between">
                    <div className="flex items-center gap-2">
                      <Clock className="w-4 h-4 text-blue-600" />
                      <span className="text-sm">Kohë mësimi</span>
                    </div>
                    <span className="font-bold">2.5 orë</span>
                  </div>
                  <div className="flex items-center justify-between">
                    <div className="flex items-center gap-2">
                      <Trophy className="w-4 h-4 text-purple-600" />
                      <span className="text-sm">Coins fituar</span>
                    </div>
                    <span className="font-bold">180 🪙</span>
                  </div>
                </div>
              </CardContent>
            </Card>

            {/* Peer Comparison */}
            <Card className="border-2 border-green-200">
              <CardHeader>
                <CardTitle className="flex items-center gap-2 text-green-700">
                  <Medal className="w-5 h-5" />
                  Krahasim me Bashkëmoshatarët
                </CardTitle>
              </CardHeader>
              <CardContent>
                <div className="text-center">
                  <div className="text-5xl font-bold text-green-600 mb-2">Top 15%</div>
                  <div className="text-sm text-gray-600 mb-4">
                    Je në 15% më të mirët e klasës tënde! 🌟
                  </div>
                  <div className="bg-green-50 p-3 rounded-lg">
                    <div className="text-xs text-green-800">
                      Vazhdoje kështu dhe do të jesh në Top 10%!
                    </div>
                  </div>
                </div>
              </CardContent>
            </Card>
          </div>
        </div>
      </div>
    </div>
  );
}
