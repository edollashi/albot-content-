import React, { useState, useEffect } from "react";
import { useNavigate, useSearchParams } from "react-router-dom";
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from "../components/ui/card";
import { Button } from "../components/ui/button";
import {
  LineChart, Line, BarChart, Bar, PieChart, Pie, Cell,
  XAxis, YAxis, CartesianGrid, Tooltip, Legend, ResponsiveContainer
} from 'recharts';
import { 
  ArrowLeft, TrendingUp, Award, Target, Calendar,
  CheckCircle, XCircle, Clock, Zap, Brain
} from "lucide-react";

const BACKEND_URL = process.env.REACT_APP_BACKEND_URL || "https://learning-platform-23.preview.emergentagent.com";

export default function ProgressAnalytics() {
  const navigate = useNavigate();
  const [searchParams] = useSearchParams();
  const userId = searchParams.get("userId") || "demo-student-1";
  
  const [loading, setLoading] = useState(true);
  const [progressData, setProgressData] = useState(null);
  const [masteryData, setMasteryData] = useState(null);
  const [recommendations, setRecommendations] = useState(null);

  useEffect(() => {
    loadAnalytics();
  }, [userId]);

  const loadAnalytics = async () => {
    try {
      setLoading(true);
      
      const [progressRes, masteryRes, recsRes] = await Promise.all([
        fetch(`${BACKEND_URL}/api/progress/${userId}`),
        fetch(`${BACKEND_URL}/api/mastery-progress/${userId}`),
        fetch(`${BACKEND_URL}/api/adaptive-recommendations/${userId}`)
      ]);

      if (progressRes.ok) {
        const data = await progressRes.json();
        setProgressData(data);
      }

      if (masteryRes.ok) {
        const data = await masteryRes.json();
        setMasteryData(data);
      }

      if (recsRes.ok) {
        const data = await recsRes.json();
        setRecommendations(data.recommendations);
      }

      setLoading(false);
    } catch (error) {
      console.error("Error loading analytics:", error);
      setLoading(false);
    }
  };

  // Prepare chart data
  const prepareProgressOverTime = () => {
    if (!progressData?.progress) return [];
    
    return progressData.progress.slice(0, 10).reverse().map((quiz, idx) => ({
      name: `Kuiz ${idx + 1}`,
      score: Math.round((quiz.score / quiz.total) * 100),
      date: new Date(quiz.timestamp).toLocaleDateString('sq-AL', { month: 'short', day: 'numeric' })
    }));
  };

  const prepareMasteryData = () => {
    if (!masteryData?.topics_mastery) return [];
    
    return Object.entries(masteryData.topics_mastery).map(([topic, data]) => ({
      name: topic.length > 20 ? topic.substring(0, 20) + '...' : topic,
      mastery: Math.round(data.level),
      status: data.status
    }));
  };

  const preparePerformanceDistribution = () => {
    if (!progressData?.progress) return [];
    
    const distribution = { excellent: 0, good: 0, average: 0, needsWork: 0 };
    
    progressData.progress.forEach(quiz => {
      const percentage = (quiz.score / quiz.total) * 100;
      if (percentage >= 90) distribution.excellent++;
      else if (percentage >= 75) distribution.good++;
      else if (percentage >= 60) distribution.average++;
      else distribution.needsWork++;
    });

    return [
      { name: 'Shkëlqyer (90%+)', value: distribution.excellent, color: '#10b981' },
      { name: 'Mirë (75-89%)', value: distribution.good, color: '#3b82f6' },
      { name: 'Mesatar (60-74%)', value: distribution.average, color: '#f59e0b' },
      { name: 'Nevojitet Punë (<60%)', value: distribution.needsWork, color: '#ef4444' }
    ];
  };

  const COLORS = ['#10b981', '#3b82f6', '#f59e0b', '#ef4444'];

  if (loading) {
    return (
      <div className="min-h-screen flex items-center justify-center">
        <div className="text-center">
          <div className="animate-spin rounded-full h-12 w-12 border-b-2 border-purple-600 mx-auto mb-4"></div>
          <p className="text-gray-600">Duke ngarkuar analizat...</p>
        </div>
      </div>
    );
  }

  const stats = progressData?.stats || {};
  const progressOverTime = prepareProgressOverTime();
  const masteryChartData = prepareMasteryData();
  const performanceDistribution = preparePerformanceDistribution();

  return (
    <div className="min-h-screen bg-gradient-to-br from-blue-50 via-purple-50 to-pink-50">
      {/* Header */}
      <div className="bg-gradient-to-r from-blue-600 via-purple-600 to-pink-600 text-white">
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
            <TrendingUp className="w-12 h-12" />
            <h1 className="text-4xl font-bold" style={{fontFamily: 'Fredoka'}}>
              Analizat e Përparimit
            </h1>
          </div>
          <p className="text-xl text-white/90">
            Statistika të detajuara dhe vizualizime të performancës tënde
          </p>
        </div>
      </div>

      <div className="container mx-auto px-4 py-12">
        {/* Quick Stats */}
        <div className="grid grid-cols-1 md:grid-cols-4 gap-6 mb-8">
          <Card>
            <CardContent className="pt-6">
              <div className="flex items-center justify-between mb-2">
                <div className="text-3xl font-bold text-blue-600">{stats.total_quizzes || 0}</div>
                <CheckCircle className="w-8 h-8 text-blue-600 opacity-50" />
              </div>
              <p className="text-sm text-gray-600">Kuize të Plotësuara</p>
            </CardContent>
          </Card>

          <Card>
            <CardContent className="pt-6">
              <div className="flex items-center justify-between mb-2">
                <div className="text-3xl font-bold text-green-600">{stats.average_percentage || 0}%</div>
                <Target className="w-8 h-8 text-green-600 opacity-50" />
              </div>
              <p className="text-sm text-gray-600">Mesatarja</p>
            </CardContent>
          </Card>

          <Card>
            <CardContent className="pt-6">
              <div className="flex items-center justify-between mb-2">
                <div className="text-3xl font-bold text-purple-600">{stats.total_score || 0}</div>
                <Award className="w-8 h-8 text-purple-600 opacity-50" />
              </div>
              <p className="text-sm text-gray-600">Pikë Totale</p>
            </CardContent>
          </Card>

          <Card>
            <CardContent className="pt-6">
              <div className="flex items-center justify-between mb-2">
                <div className="text-3xl font-bold text-orange-600">
                  {masteryData?.topics_mastery ? Object.keys(masteryData.topics_mastery).length : 0}
                </div>
                <Brain className="w-8 h-8 text-orange-600 opacity-50" />
              </div>
              <p className="text-sm text-gray-600">Tema të Studiuara</p>
            </CardContent>
          </Card>
        </div>

        <div className="grid grid-cols-1 lg:grid-cols-2 gap-8 mb-8">
          {/* Progress Over Time */}
          <Card>
            <CardHeader>
              <CardTitle className="flex items-center gap-2">
                <TrendingUp className="w-5 h-5 text-blue-600" />
                Përparimi në Kohë
              </CardTitle>
              <CardDescription>
                Rezultatet e 10 kuizeve të fundit
              </CardDescription>
            </CardHeader>
            <CardContent>
              {progressOverTime.length > 0 ? (
                <ResponsiveContainer width="100%" height={300}>
                  <LineChart data={progressOverTime}>
                    <CartesianGrid strokeDasharray="3 3" />
                    <XAxis dataKey="name" />
                    <YAxis domain={[0, 100]} />
                    <Tooltip />
                    <Legend />
                    <Line 
                      type="monotone" 
                      dataKey="score" 
                      stroke="#8b5cf6" 
                      strokeWidth={3}
                      name="Rezultati (%)"
                    />
                  </LineChart>
                </ResponsiveContainer>
              ) : (
                <div className="h-64 flex items-center justify-center text-gray-500">
                  Nuk ka të dhëna për të shfaqur akoma
                </div>
              )}
            </CardContent>
          </Card>

          {/* Performance Distribution */}
          <Card>
            <CardHeader>
              <CardTitle className="flex items-center gap-2">
                <Award className="w-5 h-5 text-purple-600" />
                Shpërndarja e Performancës
              </CardTitle>
              <CardDescription>
                Si janë shpërndarë rezultatet e tua
              </CardDescription>
            </CardHeader>
            <CardContent>
              {performanceDistribution.length > 0 && performanceDistribution.some(d => d.value > 0) ? (
                <ResponsiveContainer width="100%" height={300}>
                  <PieChart>
                    <Pie
                      data={performanceDistribution}
                      cx="50%"
                      cy="50%"
                      labelLine={false}
                      label={({ name, percent }) => `${name}: ${(percent * 100).toFixed(0)}%`}
                      outerRadius={80}
                      fill="#8884d8"
                      dataKey="value"
                    >
                      {performanceDistribution.map((entry, index) => (
                        <Cell key={`cell-${index}`} fill={entry.color} />
                      ))}
                    </Pie>
                    <Tooltip />
                  </PieChart>
                </ResponsiveContainer>
              ) : (
                <div className="h-64 flex items-center justify-center text-gray-500">
                  Nuk ka të dhëna për të shfaqur akoma
                </div>
              )}
            </CardContent>
          </Card>
        </div>

        {/* Mastery by Topic */}
        <Card className="mb-8">
          <CardHeader>
            <CardTitle className="flex items-center gap-2">
              <Target className="w-5 h-5 text-green-600" />
              Zotërimi sipas Temave
            </CardTitle>
            <CardDescription>
              Niveli i zotërimit për çdo temë që ke studiuar
            </CardDescription>
          </CardHeader>
          <CardContent>
            {masteryChartData.length > 0 ? (
              <ResponsiveContainer width="100%" height={400}>
                <BarChart data={masteryChartData} layout="vertical">
                  <CartesianGrid strokeDasharray="3 3" />
                  <XAxis type="number" domain={[0, 100]} />
                  <YAxis dataKey="name" type="category" width={150} />
                  <Tooltip />
                  <Legend />
                  <Bar dataKey="mastery" fill="#10b981" name="Zotërimi (%)">
                    {masteryChartData.map((entry, index) => {
                      const color = 
                        entry.status === "Mastered" ? "#10b981" :
                        entry.status === "Proficient" ? "#3b82f6" :
                        entry.status === "Developing" ? "#f59e0b" : "#ef4444";
                      return <Cell key={`cell-${index}`} fill={color} />;
                    })}
                  </Bar>
                </BarChart>
              </ResponsiveContainer>
            ) : (
              <div className="h-64 flex items-center justify-center text-gray-500">
                Nuk ka të dhëna për të shfaqur akoma
              </div>
            )}
          </CardContent>
        </Card>

        {/* Recommendations Section */}
        {recommendations && (
          <div className="grid grid-cols-1 lg:grid-cols-2 gap-8">
            {/* Strengths */}
            {recommendations.strength_areas && recommendations.strength_areas.length > 0 && (
              <Card className="bg-gradient-to-br from-green-50 to-emerald-50">
                <CardHeader>
                  <CardTitle className="flex items-center gap-2 text-green-700">
                    <CheckCircle className="w-5 h-5" />
                    Fushat e Forta 💪
                  </CardTitle>
                </CardHeader>
                <CardContent>
                  <div className="space-y-3">
                    {recommendations.strength_areas.map((area, idx) => (
                      <div key={idx} className="bg-white p-4 rounded-lg border-2 border-green-200">
                        <div className="flex items-center justify-between">
                          <div>
                            <div className="font-semibold">{area.topic}</div>
                            <div className="text-sm text-gray-600 mt-1">{area.message}</div>
                          </div>
                          <div className="text-2xl font-bold text-green-600">
                            {Math.round(area.score)}%
                          </div>
                        </div>
                      </div>
                    ))}
                  </div>
                </CardContent>
              </Card>
            )}

            {/* Improvement Areas */}
            {recommendations.improvement_areas && recommendations.improvement_areas.length > 0 && (
              <Card className="bg-gradient-to-br from-orange-50 to-red-50">
                <CardHeader>
                  <CardTitle className="flex items-center gap-2 text-orange-700">
                    <XCircle className="w-5 h-5" />
                    Fusha për Përmirësim 📈
                  </CardTitle>
                </CardHeader>
                <CardContent>
                  <div className="space-y-3">
                    {recommendations.improvement_areas.map((area, idx) => (
                      <div key={idx} className="bg-white p-4 rounded-lg border-2 border-orange-200">
                        <div className="font-semibold mb-2">{area.topic}</div>
                        <div className="text-sm text-gray-600 mb-2">{area.message}</div>
                        <div className="text-lg font-bold text-orange-600 mb-2">
                          {Math.round(area.score)}%
                        </div>
                        <div className="text-xs">
                          <span className="font-semibold">Veprime:</span>
                          <ul className="ml-4 mt-1 space-y-1">
                            {area.suggested_actions?.map((action, i) => (
                              <li key={i}>• {action}</li>
                            ))}
                          </ul>
                        </div>
                      </div>
                    ))}
                  </div>
                </CardContent>
              </Card>
            )}
          </div>
        )}
      </div>
    </div>
  );
}
