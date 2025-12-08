import { useState, useEffect } from "react";
import { useParams, useNavigate } from "react-router-dom";
import axios from "axios";
import { API } from "../App";
import { Button } from "../components/ui/button";
import { ArrowLeft, Trophy, Star, Award, TrendingUp, Brain, Zap, ShoppingBag } from "lucide-react";
import { toast } from "sonner";

const BACKEND_URL = process.env.REACT_APP_BACKEND_URL || 
  (window.location.hostname === 'localhost' ? '' : 'https://balkan-tutor.emergent.host');

export default function Dashboard() {
  const { userId } = useParams();
  const navigate = useNavigate();
  const [user, setUser] = useState(null);
  const [progressData, setProgressData] = useState(null);
  const [avatar, setAvatar] = useState(null);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    const userData = localStorage.getItem("albot_user");
    if (!userData) {
      navigate("/");
      return;
    }
    
    setUser(JSON.parse(userData));
    loadProgress();
  }, [userId]);

  const loadProgress = async () => {
    try {
      const response = await axios.get(`${API}/progress/${userId}`);
      setProgressData(response.data);
      
      // Load avatar data
      const avatarRes = await fetch(`${BACKEND_URL}/api/school/avatar/${userId}`);
      if (avatarRes.ok) {
        const avatarData = await avatarRes.json();
        setAvatar(avatarData);
      }
    } catch (error) {
      console.error(error);
      toast.error("Loading error");
    }
    setLoading(false);
  };

  if (!user || loading) return (
    <div className="min-h-screen flex items-center justify-center">
      <div className="animate-spin w-12 h-12 border-4 border-blue-500 border-t-transparent rounded-full"></div>
    </div>
  );

  const stats = progressData?.stats || {};

  return (
    <div className="min-h-screen bg-gradient-to-br from-indigo-100 via-purple-50 to-pink-100">
      {/* Header */}
      <div className="bg-white/80 backdrop-blur-sm border-b border-gray-200 sticky top-0 z-50">
        <div className="container mx-auto px-4 py-4 flex items-center justify-between">
          <Button
            data-testid="back-btn"
            variant="ghost"
            onClick={() => navigate("/subjects")}
            className="flex items-center gap-2"
          >
            <ArrowLeft className="w-5 h-5" />
            {user.language === "sq" ? "Prapa" : "Back"}
          </Button>
          
          <div className="flex items-center gap-3">
            {/* Coins Display */}
            <div className="bg-gradient-to-r from-yellow-400 to-orange-400 px-4 py-2 rounded-full shadow-lg">
              <span className="text-lg font-black text-white">
                🪙 {avatar?.available_coins || 0}
              </span>
            </div>
            
            <Button
              onClick={() => navigate(`/my-robot?userId=${userId}`)}
              className="bg-gradient-to-r from-blue-500 to-cyan-500 hover:from-blue-600 hover:to-cyan-600"
            >
              🤖 {user.language === "sq" ? "Roboti Im" : "My Robot"}
            </Button>
            
            <Button
              onClick={() => navigate(`/avatar-shop?userId=${userId}`)}
              className="bg-gradient-to-r from-pink-600 to-purple-600 hover:from-pink-700 hover:to-purple-700"
            >
              <ShoppingBag className="w-5 h-5 mr-2" />
              {user.language === "sq" ? "Dyqani" : "Shop"}
            </Button>
            
            <Button
              onClick={() => navigate(`/analytics?userId=${userId}`)}
              className="bg-gradient-to-r from-blue-600 to-purple-600 hover:from-blue-700 hover:to-purple-700"
            >
              <TrendingUp className="w-5 h-5 mr-2" />
              {user.language === "sq" ? "Analizat" : "Analytics"}
            </Button>
          </div>
        </div>
      </div>

      <div className="container mx-auto px-4 py-12">
        {/* User Info */}
        <div className="max-w-4xl mx-auto mb-12 text-center">
          <div className="inline-flex items-center justify-center w-20 h-20 bg-gradient-to-br from-purple-500 to-pink-500 rounded-full shadow-xl mb-4">
            <span className="text-3xl font-bold text-white">{user.name[0].toUpperCase()}</span>
          </div>
          <h1 className="text-4xl font-bold mb-2" style={{fontFamily: 'Fredoka'}}>
            {user.name}
          </h1>
          <p className="text-gray-600 text-lg">
            {user.age_group} {user.language === "sq" ? "vjeç" : "years"}
          </p>
        </div>

        {/* Adaptive Learning CTA */}
        <div className="max-w-5xl mx-auto mb-8">
          <div className="bg-gradient-to-r from-purple-600 via-blue-600 to-cyan-600 rounded-2xl shadow-2xl p-8 text-white">
            <div className="flex items-center justify-between">
              <div className="flex-1">
                <div className="flex items-center gap-3 mb-3">
                  <Brain className="w-10 h-10" />
                  <h3 className="text-2xl font-bold" style={{fontFamily: 'Fredoka'}}>
                    {user.language === "sq" ? "Mësim Adaptiv me AI" : "AI Adaptive Learning"}
                  </h3>
                </div>
                <p className="text-white/90 mb-4 text-lg">
                  {user.language === "sq" 
                    ? "Kuize të personalizuara që përshtaten me nivelin tënd! Si Atom Learning 🚀" 
                    : "Personalized quizzes that adapt to your level! Like Atom Learning 🚀"}
                </p>
                <Button
                  size="lg"
                  variant="secondary"
                  onClick={() => navigate(`/adaptive?userId=${userId}`)}
                  className="font-bold"
                >
                  <Zap className="w-5 h-5 mr-2" />
                  {user.language === "sq" ? "Shko te Mësimi Adaptiv" : "Go to Adaptive Learning"}
                </Button>
              </div>
              <div className="hidden md:block">
                <div className="text-8xl opacity-20">🧠</div>
              </div>
            </div>
          </div>
        </div>

        {/* Stats Cards */}
        <div className="max-w-5xl mx-auto grid grid-cols-1 md:grid-cols-4 gap-6 mb-12">
          <div className="bg-white rounded-2xl shadow-lg p-6">
            <div className="w-12 h-12 bg-gradient-to-br from-blue-400 to-blue-600 rounded-xl flex items-center justify-center mb-3">
              <TrendingUp className="w-6 h-6 text-white" />
            </div>
            <div className="text-3xl font-bold mb-1">{stats.total_quizzes || 0}</div>
            <div className="text-gray-600 text-sm">
              {user.language === "sq" ? "Kuize" : "Quizzes"}
            </div>
          </div>

          <div className="bg-white rounded-2xl shadow-lg p-6">
            <div className="w-12 h-12 bg-gradient-to-br from-green-400 to-green-600 rounded-xl flex items-center justify-center mb-3">
              <Star className="w-6 h-6 text-white" />
            </div>
            <div className="text-3xl font-bold mb-1">{stats.average_percentage || 0}%</div>
            <div className="text-gray-600 text-sm">
              {user.language === "sq" ? "Mesatare" : "Average"}
            </div>
          </div>

          <div className="bg-white rounded-2xl shadow-lg p-6">
            <div className="w-12 h-12 bg-gradient-to-br from-purple-400 to-purple-600 rounded-xl flex items-center justify-center mb-3">
              <Trophy className="w-6 h-6 text-white" />
            </div>
            <div className="text-3xl font-bold mb-1">{stats.total_score || 0}</div>
            <div className="text-gray-600 text-sm">
              {user.language === "sq" ? "Pikë" : "Points"}
            </div>
          </div>

          <div className="bg-white rounded-2xl shadow-lg p-6">
            <div className="w-12 h-12 bg-gradient-to-br from-yellow-400 to-orange-600 rounded-xl flex items-center justify-center mb-3">
              <Award className="w-6 h-6 text-white" />
            </div>
            <div className="text-3xl font-bold mb-1">{stats.badges?.length || 0}</div>
            <div className="text-gray-600 text-sm">
              {user.language === "sq" ? "Shabllone" : "Badges"}
            </div>
          </div>
        </div>

        {/* Badges */}
        {stats.badges && stats.badges.length > 0 && (
          <div className="max-w-4xl mx-auto mb-12">
            <h2 className="text-2xl font-bold mb-6" style={{fontFamily: 'Fredoka'}}>
              {user.language === "sq" ? "Shabllone të Fituara" : "Earned Badges"}
            </h2>
            <div className="flex gap-4 flex-wrap">
              {stats.badges.map((badge, index) => (
                <div key={index} className="px-6 py-3 bg-gradient-to-r from-yellow-400 to-orange-400 text-white rounded-full font-semibold shadow-lg">
                  {badge === "perfect_score" ? "🏆 " : "⭐ "}
                  {badge.replace("_", " ").toUpperCase()}
                </div>
              ))}
            </div>
          </div>
        )}

        {/* Recent Activity */}
        <div className="max-w-4xl mx-auto">
          <h2 className="text-2xl font-bold mb-6" style={{fontFamily: 'Fredoka'}}>
            {user.language === "sq" ? "Aktiviteti i Fundit" : "Recent Activity"}
          </h2>
          
          {progressData?.progress && progressData.progress.length > 0 ? (
            <div className="space-y-4">
              {progressData.progress.slice(0, 5).map((item, index) => (
                <div key={index} className="bg-white rounded-2xl shadow-lg p-6 flex items-center justify-between">
                  <div>
                    <div className="font-semibold text-lg mb-1">
                      {user.language === "sq" ? "Kuiz" : "Quiz"} #{item.quiz_id.slice(0, 8)}
                    </div>
                    <div className="text-gray-600 text-sm">
                      {new Date(item.timestamp).toLocaleDateString(user.language === "sq" ? "sq-AL" : "en-US")}
                    </div>
                  </div>
                  <div className="text-right">
                    <div className="text-2xl font-bold">
                      {item.score}/{item.total}
                    </div>
                    <div className="text-sm text-gray-600">
                      {Math.round((item.score / item.total) * 100)}%
                    </div>
                  </div>
                </div>
              ))}
            </div>
          ) : (
            <div className="bg-white rounded-2xl shadow-lg p-12 text-center">
              <p className="text-gray-500 text-lg">
                {user.language === "sq"
                  ? "Nuk ka aktivitet ende. Fillo një kuiz!"
                  : "No activity yet. Start a quiz!"
                }
              </p>
              <Button
                data-testid="start-learning-btn"
                onClick={() => navigate("/subjects")}
                className="mt-6 bg-gradient-to-r from-blue-500 to-purple-500 hover:from-blue-600 hover:to-purple-600 text-white px-8 py-6 text-lg rounded-xl"
              >
                {user.language === "sq" ? "Fillo Mësimin" : "Start Learning"}
              </Button>
              
              {/* Times Table Rock Stars Button */}
              <Button
                onClick={() => navigate("/times-table-rock-stars")}
                className="mt-4 bg-gradient-to-r from-pink-500 to-red-500 hover:from-pink-600 hover:to-red-600 text-white px-8 py-6 text-lg rounded-xl font-black"
              >
                🎸 Times Table Rock Stars
              </Button>
              
              {/* Mësimet Button */}
              <div className="flex gap-4 mt-4">
                <Button
                  onClick={() => navigate(`/lessons?subject=math&grade=${user.grade || 2}`)}
                  className="flex-1 bg-gradient-to-r from-green-500 to-teal-500 hover:from-green-600 hover:to-teal-600 text-white px-8 py-6 text-lg rounded-xl font-bold"
                >
                  📚 Mësimet (Bazike)
                </Button>
                <Button
                  onClick={() => navigate(`/enhanced-lessons?subject=math&grade=${user.grade || 2}`)}
                  className="flex-1 bg-gradient-to-r from-purple-500 to-pink-500 hover:from-purple-600 hover:to-pink-600 text-white px-8 py-6 text-lg rounded-xl font-bold animate-pulse"
                >
                  🚀 Mësimet REVOLUCIONARE!
                </Button>
              </div>
            </div>
          )}
        </div>
      </div>
    </div>
  );
}