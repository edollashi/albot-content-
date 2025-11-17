import { useState, useEffect } from 'react';
import { useNavigate } from 'react-router-dom';
import { Card, CardContent, CardHeader, CardTitle } from '../components/ui/card';
import { Button } from '../components/ui/button';
import { 
  TrendingUp, TrendingDown, Calendar, Clock, Target, Award, 
  BarChart3, PieChart, Activity, ArrowLeft, CheckCircle, XCircle,
  BookOpen, Brain, Zap, Trophy, Star
} from 'lucide-react';
import { API } from '../App';
import StudentSidebar from '../components/StudentSidebar';
import { LineChart, Line, BarChart, Bar, PieChart as RePieChart, Pie, Cell, XAxis, YAxis, CartesianGrid, Tooltip, Legend, ResponsiveContainer } from 'recharts';
import '../styles/quiz-animations.css';

export default function DetailedStats() {
  const navigate = useNavigate();
  const userId = localStorage.getItem('userId');
  
  const [stats, setStats] = useState({
    totalQuizzes: 0,
    totalCorrect: 0,
    totalQuestions: 0,
    averageScore: 0,
    perfectQuizzes: 0,
    studyStreak: 0,
    strongestSubject: '',
    weakestSubject: '',
    recentActivity: [],
    performanceBySubject: [],
    performanceOverTime: [],
    accuracyByDifficulty: []
  });
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    loadDetailedStats();
  }, []);

  const loadDetailedStats = async () => {
    try {
      // Load progress (quiz results)
      const progressRes = await fetch(`${API}/progress/${userId}`);
      let progressList = [];
      if (progressRes.ok) {
        const data = await progressRes.json();
        progressList = data.progress || [];
        console.log('Loaded progress:', progressList.length, 'quizzes');
      }

      // Calculate stats from progress
      const totalQuizzes = progressList.length;
      const averageScore = progressList.length > 0 
        ? (progressList.reduce((sum, p) => sum + p.percentage, 0) / progressList.length)
        : 0;
      
      const perfectQuizzes = progressList.filter(p => p.percentage === 100).length;

      // Performance by subject from quiz_id
      const bySubject = {};
      progressList.forEach(p => {
        // Extract subject from quiz_id (e.g., math_grade2_addition_20 -> math)
        const quizId = p.quiz_id || '';
        const subject = quizId.split('_')[0] || 'other';
        const subjectName = subject === 'math' ? 'Matematikë' :
                           subject === 'science' ? 'Shkencë' :
                           subject === 'english' ? 'Anglisht' :
                           subject === 'culture' ? 'Kulturë' :
                           subject === 'tech' ? 'Teknologji' :
                           'Tjetër';
        
        if (!bySubject[subjectName]) {
          bySubject[subjectName] = { total: 0, sum: 0, count: 0 };
        }
        bySubject[subjectName].sum += p.percentage;
        bySubject[subjectName].count += 1;
        bySubject[subjectName].total = bySubject[subjectName].sum / bySubject[subjectName].count;
      });

      const performanceBySubject = Object.keys(bySubject).map(subject => ({
        subject,
        score: Math.round(bySubject[subject].total),
        count: bySubject[subject].count
      }));

      // Find strongest and weakest
      const sorted = [...performanceBySubject].sort((a, b) => b.score - a.score);
      const strongestSubject = sorted[0]?.subject || 'N/A';
      const weakestSubject = sorted[sorted.length - 1]?.subject || 'N/A';

      // Performance over time (last 10 quizzes)
      const performanceOverTime = grades.slice(-10).map((g, idx) => ({
        quiz: `Kuiz ${idx + 1}`,
        score: Math.round(g.grade_value * 20),
        date: g.date || ''
      }));

      // Accuracy by difficulty (mock data for now - would need quiz difficulty info)
      const accuracyByDifficulty = [
        { difficulty: 'E Lehtë', accuracy: 85, count: Math.floor(totalQuizzes * 0.5) },
        { difficulty: 'Mesatare', accuracy: 70, count: Math.floor(totalQuizzes * 0.3) },
        { difficulty: 'E Vështirë', accuracy: 55, count: Math.floor(totalQuizzes * 0.2) }
      ];

      // Recent activity (last 5)
      const recentActivity = grades.slice(-5).reverse().map(g => ({
        subject: g.subject_name_sq || 'Kuiz',
        score: Math.round(g.grade_value * 20),
        grade: g.grade_value,
        date: g.date || new Date().toISOString().split('T')[0]
      }));

      setStats({
        totalQuizzes,
        totalCorrect: Math.round(averageScore * totalQuizzes / 100),
        totalQuestions: totalQuizzes * 10, // Assume 10 questions per quiz
        averageScore: Math.round(averageScore),
        perfectQuizzes,
        studyStreak: Math.min(totalQuizzes, 7), // Mock streak
        strongestSubject,
        weakestSubject,
        recentActivity,
        performanceBySubject,
        performanceOverTime,
        accuracyByDifficulty
      });

      setLoading(false);
    } catch (error) {
      console.error('Error loading stats:', error);
      setLoading(false);
    }
  };

  const COLORS = ['#8b5cf6', '#ec4899', '#3b82f6', '#10b981', '#f59e0b', '#ef4444'];

  if (loading) {
    return (
      <div className="min-h-screen bg-gradient-to-b from-blue-50 to-purple-50 flex items-center justify-center">
        <div className="text-2xl">Duke ngarkuar statistikat...</div>
      </div>
    );
  }

  return (
    <div className="min-h-screen bg-gradient-to-br from-purple-100 via-pink-100 to-blue-100">
      <StudentSidebar />
      
      <div className="flex-1 lg:ml-64 transition-all duration-300">
        {/* Header */}
        <div className="bg-white shadow-md sticky top-0 z-10">
          <div className="max-w-7xl mx-auto px-4 py-4">
            <div className="flex items-center gap-4">
              <Button variant="outline" onClick={() => navigate(-1)}>
                <ArrowLeft className="w-5 h-5" />
              </Button>
              <div>
                <h1 className="text-3xl font-bold text-gray-900 flex items-center gap-2">
                  <BarChart3 className="w-8 h-8 text-purple-600" />
                  Statistika të Detajuara
                </h1>
                <p className="text-gray-600">Analiza e plotë e performances tënde</p>
              </div>
            </div>
          </div>
        </div>

        <div className="max-w-7xl mx-auto px-4 py-6 space-y-6">
          {/* Overview Cards */}
          <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-4">
            <Card className="bg-gradient-to-br from-blue-50 to-cyan-50 border-2 border-blue-200">
              <CardContent className="p-6">
                <div className="flex items-center justify-between mb-2">
                  <BookOpen className="w-10 h-10 text-blue-600" />
                  <TrendingUp className="w-6 h-6 text-green-600" />
                </div>
                <div className="text-4xl font-bold text-blue-900">{stats.totalQuizzes}</div>
                <div className="text-sm text-blue-700">Kuize të Kryera</div>
              </CardContent>
            </Card>

            <Card className="bg-gradient-to-br from-green-50 to-emerald-50 border-2 border-green-200">
              <CardContent className="p-6">
                <div className="flex items-center justify-between mb-2">
                  <Target className="w-10 h-10 text-green-600" />
                  <Star className="w-6 h-6 text-yellow-600" />
                </div>
                <div className="text-4xl font-bold text-green-900">{stats.averageScore}%</div>
                <div className="text-sm text-green-700">Mesatarja Totale</div>
              </CardContent>
            </Card>

            <Card className="bg-gradient-to-br from-yellow-50 to-amber-50 border-2 border-yellow-200">
              <CardContent className="p-6">
                <div className="flex items-center justify-between mb-2">
                  <Trophy className="w-10 h-10 text-yellow-600" />
                  <CheckCircle className="w-6 h-6 text-green-600" />
                </div>
                <div className="text-4xl font-bold text-yellow-900">{stats.perfectQuizzes}</div>
                <div className="text-sm text-yellow-700">Kuize 100%</div>
              </CardContent>
            </Card>

            <Card className="bg-gradient-to-br from-purple-50 to-pink-50 border-2 border-purple-200">
              <CardContent className="p-6">
                <div className="flex items-center justify-between mb-2">
                  <Zap className="w-10 h-10 text-purple-600" />
                  <Activity className="w-6 h-6 text-orange-600" />
                </div>
                <div className="text-4xl font-bold text-purple-900">{stats.studyStreak}</div>
                <div className="text-sm text-purple-700">Ditë Rresht</div>
              </CardContent>
            </Card>
          </div>

          {/* Performance Over Time Chart */}
          <Card>
            <CardHeader>
              <CardTitle className="flex items-center gap-2">
                <TrendingUp className="w-6 h-6 text-blue-600" />
                Performance në Kohë
              </CardTitle>
            </CardHeader>
            <CardContent>
              <ResponsiveContainer width="100%" height={300}>
                <LineChart data={stats.performanceOverTime}>
                  <CartesianGrid strokeDasharray="3 3" />
                  <XAxis dataKey="quiz" />
                  <YAxis domain={[0, 100]} />
                  <Tooltip />
                  <Legend />
                  <Line 
                    type="monotone" 
                    dataKey="score" 
                    stroke="#8b5cf6" 
                    strokeWidth={3}
                    name="Rezultati (%)"
                    dot={{ fill: '#8b5cf6', r: 6 }}
                  />
                </LineChart>
              </ResponsiveContainer>
            </CardContent>
          </Card>

          {/* Subject Performance */}
          <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
            {/* Bar Chart */}
            <Card>
              <CardHeader>
                <CardTitle className="flex items-center gap-2">
                  <BarChart3 className="w-6 h-6 text-purple-600" />
                  Performance sipas Lëndës
                </CardTitle>
              </CardHeader>
              <CardContent>
                <ResponsiveContainer width="100%" height={300}>
                  <BarChart data={stats.performanceBySubject}>
                    <CartesianGrid strokeDasharray="3 3" />
                    <XAxis dataKey="subject" />
                    <YAxis domain={[0, 100]} />
                    <Tooltip />
                    <Bar dataKey="score" fill="#8b5cf6" name="Rezultati (%)">
                      {stats.performanceBySubject.map((entry, index) => (
                        <Cell key={`cell-${index}`} fill={COLORS[index % COLORS.length]} />
                      ))}
                    </Bar>
                  </BarChart>
                </ResponsiveContainer>
              </CardContent>
            </Card>

            {/* Strengths & Weaknesses */}
            <Card>
              <CardHeader>
                <CardTitle className="flex items-center gap-2">
                  <Brain className="w-6 h-6 text-pink-600" />
                  Pikat e Forta & Dobëta
                </CardTitle>
              </CardHeader>
              <CardContent className="space-y-4">
                <div className="bg-green-50 p-4 rounded-xl border-2 border-green-200">
                  <div className="flex items-center gap-3 mb-2">
                    <CheckCircle className="w-6 h-6 text-green-600" />
                    <span className="font-semibold text-green-900">Lënda më e Fortë</span>
                  </div>
                  <div className="text-2xl font-bold text-green-700">{stats.strongestSubject}</div>
                  <p className="text-sm text-green-600 mt-1">Vazhdo kështu! Je shumë i mirë në këtë lëndë! 🌟</p>
                </div>

                <div className="bg-orange-50 p-4 rounded-xl border-2 border-orange-200">
                  <div className="flex items-center gap-3 mb-2">
                    <XCircle className="w-6 h-6 text-orange-600" />
                    <span className="font-semibold text-orange-900">Duhet Përmirësim</span>
                  </div>
                  <div className="text-2xl font-bold text-orange-700">{stats.weakestSubject}</div>
                  <p className="text-sm text-orange-600 mt-1">Përqendrohu më shumë këtu! 💪 Çdo përpjekje të përmirëson!</p>
                </div>

                <div className="bg-blue-50 p-4 rounded-xl border-2 border-blue-200">
                  <div className="flex items-center gap-3 mb-2">
                    <Award className="w-6 h-6 text-blue-600" />
                    <span className="font-semibold text-blue-900">Rekomandimi</span>
                  </div>
                  <p className="text-sm text-blue-700">
                    Provoni më shumë kuize në <span className="font-bold">{stats.weakestSubject}</span> për të përmirësuar rezultatin tuaj!
                  </p>
                </div>
              </CardContent>
            </Card>
          </div>

          {/* Recent Activity */}
          <Card>
            <CardHeader>
              <CardTitle className="flex items-center gap-2">
                <Activity className="w-6 h-6 text-orange-600" />
                Aktiviteti i Fundit
              </CardTitle>
            </CardHeader>
            <CardContent>
              <div className="space-y-3">
                {stats.recentActivity.map((activity, idx) => (
                  <div 
                    key={idx}
                    className="flex items-center justify-between p-4 bg-gray-50 rounded-xl hover:bg-gray-100 transition-all"
                  >
                    <div className="flex items-center gap-4">
                      <div className={`w-12 h-12 rounded-full flex items-center justify-center ${
                        activity.score >= 80 ? 'bg-green-100' : activity.score >= 60 ? 'bg-yellow-100' : 'bg-red-100'
                      }`}>
                        {activity.score >= 80 ? '🎉' : activity.score >= 60 ? '👍' : '💪'}
                      </div>
                      <div>
                        <div className="font-semibold text-gray-900">{activity.subject}</div>
                        <div className="text-sm text-gray-600 flex items-center gap-2">
                          <Calendar className="w-4 h-4" />
                          {activity.date}
                        </div>
                      </div>
                    </div>
                    <div className="text-right">
                      <div className={`text-3xl font-bold ${
                        activity.score >= 80 ? 'text-green-600' : activity.score >= 60 ? 'text-yellow-600' : 'text-red-600'
                      }`}>
                        {activity.score}%
                      </div>
                      <div className="text-sm text-gray-600">Nota {activity.grade.toFixed(1)}</div>
                    </div>
                  </div>
                ))}

                {stats.recentActivity.length === 0 && (
                  <div className="text-center py-8 text-gray-500">
                    <Activity className="w-12 h-12 mx-auto mb-2 opacity-50" />
                    <p>Asnjë aktivitet ende. Filloni të bëni kuize!</p>
                  </div>
                )}
              </div>
            </CardContent>
          </Card>

          {/* Study Tips */}
          <Card className="bg-gradient-to-br from-indigo-50 to-purple-50 border-2 border-indigo-200">
            <CardHeader>
              <CardTitle className="flex items-center gap-2">
                <Brain className="w-6 h-6 text-indigo-600" />
                Këshilla për Studim
              </CardTitle>
            </CardHeader>
            <CardContent className="space-y-3">
              <div className="flex items-start gap-3">
                <div className="text-2xl">📚</div>
                <div>
                  <div className="font-semibold text-indigo-900">Konsistenca është Çelësi</div>
                  <p className="text-sm text-indigo-700">Bëj të paktën 1 kuiz çdo ditë për të mbajtur aftësitë të freskëta!</p>
                </div>
              </div>
              <div className="flex items-start gap-3">
                <div className="text-2xl">🎯</div>
                <div>
                  <div className="font-semibold text-indigo-900">Fokusohuni në Pikat e Dobëta</div>
                  <p className="text-sm text-indigo-700">Përqendrohuni në lëndët ku keni më pak rezultate për përmirësim më të shpejtë.</p>
                </div>
              </div>
              <div className="flex items-start gap-3">
                <div className="text-2xl">⏰</div>
                <div>
                  <div className="font-semibold text-indigo-900">Përsëritni Rregullisht</div>
                  <p className="text-sm text-indigo-700">Përsëritni kuizet e vjetra për të forcuar njohuritë!</p>
                </div>
              </div>
            </CardContent>
          </Card>
        </div>
      </div>
    </div>
  );
}
