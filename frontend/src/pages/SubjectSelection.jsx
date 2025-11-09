import { useState, useEffect } from "react";
import { useNavigate } from "react-router-dom";
import axios from "axios";
import { API } from "../App";
import { Button } from "../components/ui/button";
import { Input } from "../components/ui/input";
import { Calculator, Atom, BookOpen, Landmark, Laptop, Heart, Search, User, ArrowLeft } from "lucide-react";
import { toast } from "sonner";

const iconMap = {
  calculator: Calculator,
  atom: Atom,
  "book-open": BookOpen,
  landmark: Landmark,
  laptop: Laptop,
  heart: Heart
};

export default function SubjectSelection() {
  const navigate = useNavigate();
  const [user, setUser] = useState(null);
  const [subjects, setSubjects] = useState([]);
  const [searchQuery, setSearchQuery] = useState("");
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    const userData = localStorage.getItem("albot_user");
    if (!userData) {
      // Create demo user for testing
      const demoUser = {
        id: "demo-user-" + Date.now(),
        name: "Demo User",
        age_group: "6-10",
        language: "sq",
        role: "student"
      };
      localStorage.setItem("albot_user", JSON.stringify(demoUser));
      setUser(demoUser);
      loadSubjects(demoUser.age_group);
      toast.info("Duke përdorur modalitetin demo - Regjistrohu për të ruajtur progresin!");
      return;
    }
    
    const parsedUser = JSON.parse(userData);
    setUser(parsedUser);
    loadSubjects(parsedUser.age_group);
  }, []);

  const loadSubjects = async (ageGroup) => {
    try {
      const response = await axios.get(`${API}/subjects`, {
        params: { age_group: ageGroup }
      });
      setSubjects(response.data);
    } catch (error) {
      console.error(error);
      toast.error(user?.language === "sq" ? "Gabim në ngarkim" : "Loading error");
    }
    setLoading(false);
  };

  const handleSubjectClick = async (subjectId) => {
    try {
      const response = await axios.get(`${API}/modules`, {
        params: { subject_id: subjectId }
      });
      
      if (response.data.length === 0) {
        toast.info(user?.language === "sq" ? "Së shpejti!" : "Coming soon!");
        return;
      }
      
      navigate(`/module/${response.data[0].id}`, { state: { subject: subjectId } });
    } catch (error) {
      console.error(error);
    }
  };

  const filteredSubjects = subjects.filter(s => {
    const searchLower = searchQuery.toLowerCase();
    return (
      s.name_sq.toLowerCase().includes(searchLower) ||
      s.name_en.toLowerCase().includes(searchLower)
    );
  });

  if (!user) return null;

  return (
    <div className="min-h-screen bg-gradient-to-br from-emerald-100 via-teal-50 to-cyan-100">
      {/* Header */}
      <div className="bg-white/80 backdrop-blur-sm border-b border-gray-200 sticky top-0 z-50">
        <div className="container mx-auto px-4 py-4">
          <div className="flex items-center justify-between">
            <Button
              data-testid="back-btn"
              variant="ghost"
              onClick={() => navigate("/")}
              className="flex items-center gap-2"
            >
              <ArrowLeft className="w-5 h-5" />
              {user.language === "sq" ? "Prapa" : "Back"}
            </Button>
            
            <div className="flex items-center gap-3">
              <span className="font-semibold text-lg">{user.name}</span>
              <Button
                data-testid="dashboard-btn"
                variant="outline"
                onClick={() => navigate(`/dashboard/${user.id}`)}
                className="flex items-center gap-2"
              >
                <User className="w-4 h-4" />
                {user.language === "sq" ? "Profili" : "Profile"}
              </Button>
            </div>
          </div>
        </div>
      </div>

      <div className="container mx-auto px-4 py-12">
        {/* Title */}
        <div className="text-center mb-12">
          <h1 className="text-4xl sm:text-5xl font-bold mb-4" style={{fontFamily: 'Fredoka'}}>
            <span className="bg-gradient-to-r from-emerald-600 to-cyan-600 bg-clip-text text-transparent">
              {user.language === "sq" ? "Zgjidh Lëndën" : "Choose Subject"}
            </span>
          </h1>
          <p className="text-gray-600 text-lg">
            {user.language === "sq"
              ? "Çfarë dëshiron të mësosh sot?"
              : "What do you want to learn today?"
            }
          </p>
        </div>

        {/* Search */}
        <div className="max-w-md mx-auto mb-12">
          <div className="relative">
            <Search className="absolute left-4 top-1/2 transform -translate-y-1/2 w-5 h-5 text-gray-400" />
            <Input
              data-testid="search-input"
              placeholder={user.language === "sq" ? "Kërko lëndë..." : "Search subject..."}
              value={searchQuery}
              onChange={(e) => setSearchQuery(e.target.value)}
              className="pl-12 h-14 text-base border-2 border-gray-200 rounded-2xl"
            />
          </div>
        </div>

        {/* Subjects Grid */}
        {loading ? (
          <div className="text-center py-20">
            <div className="inline-block animate-spin w-12 h-12 border-4 border-blue-500 border-t-transparent rounded-full"></div>
          </div>
        ) : (
          <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6 max-w-6xl mx-auto">
            {/* AI Quiz Creator - Special Card */}
            <div
              onClick={() => navigate("/ai-quiz-creator")}
              className="bg-gradient-to-br from-purple-600 via-pink-600 to-blue-600 rounded-3xl shadow-2xl hover:shadow-3xl p-8 cursor-pointer transform hover:-translate-y-2 transition-all animate-fadeIn border-4 border-white"
            >
              <div className="text-center">
                <div className="text-6xl mb-4">🤖✨</div>
                <h3 className="text-2xl font-black text-white mb-2" style={{fontFamily: 'Fredoka'}}>
                  KUIZ ME AI
                </h3>
                <p className="text-white/90 text-sm font-semibold mb-3">
                  {user.language === "sq" ? "Krijo kuiz të personalizuar për çdo temë!" : "Create custom quiz for any topic!"}
                </p>
                <div className="mt-4 bg-white/20 rounded-full py-2 px-4 inline-block">
                  <span className="text-white font-bold">✨ AI POWERED</span>
                </div>
              </div>
            </div>

            {/* Times Table Rock Stars - Special Card */}
            <div
              data-testid="timestable-card"
              onClick={() => navigate("/times-table-rock-stars")}
              className="bg-gradient-to-br from-pink-500 via-red-500 to-orange-500 rounded-3xl shadow-2xl hover:shadow-3xl p-8 cursor-pointer transform hover:-translate-y-2 transition-all animate-fadeIn border-4 border-yellow-300"
            >
              <div className="text-center">
                <div className="text-6xl mb-4 animate-bounce">🎸</div>
                <h3 className="text-2xl font-black text-white mb-2" style={{fontFamily: 'Fredoka'}}>
                  TIMES TABLE<br/>ROCK STARS
                </h3>
                <p className="text-yellow-100 text-sm font-semibold">
                  {user.language === "sq" ? "Mëso tabelën e shumëzimit duke u argëtuar!" : "Learn multiplication tables with fun!"}
                </p>
                <div className="mt-4 bg-white/20 rounded-full py-2 px-4 inline-block">
                  <span className="text-white font-bold">🔥 LOJË E RE!</span>
                </div>
              </div>
            </div>

            {filteredSubjects.map((subject, index) => {
              const Icon = iconMap[subject.icon] || BookOpen;
              const gradients = [
                "from-blue-400 to-blue-600",
                "from-purple-400 to-purple-600",
                "from-pink-400 to-pink-600",
                "from-green-400 to-green-600",
                "from-orange-400 to-orange-600",
                "from-red-400 to-red-600"
              ];
              const gradient = gradients[index % gradients.length];

              return (
                <div
                  key={subject.id}
                  data-testid={`subject-card-${subject.id}`}
                  onClick={() => handleSubjectClick(subject.id)}
                  className="bg-white rounded-3xl shadow-lg hover:shadow-2xl p-8 cursor-pointer transform hover:-translate-y-2 transition-all animate-fadeIn"
                  style={{animationDelay: `${index * 0.1}s`}}
                >
                  <div className={`w-16 h-16 bg-gradient-to-br ${gradient} rounded-2xl flex items-center justify-center mb-5 shadow-lg`}>
                    <Icon className="w-8 h-8 text-white" />
                  </div>
                  
                  <h3 className="text-xl font-bold mb-2" style={{fontFamily: 'Fredoka'}}>
                    {user.language === "sq" ? subject.name_sq : subject.name_en}
                  </h3>
                  
                  <p className="text-gray-600 text-sm">
                    {user.language === "sq" ? subject.description_sq : subject.description_en}
                  </p>
                </div>
              );
            })}
          </div>
        )}

        {filteredSubjects.length === 0 && !loading && (
          <div className="text-center py-20">
            <p className="text-gray-500 text-lg">
              {user.language === "sq" ? "Nuk u gjet asgjë" : "Nothing found"}
            </p>
          </div>
        )}
      </div>
    </div>
  );
}