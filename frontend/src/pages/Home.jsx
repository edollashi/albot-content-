import { useState } from "react";
import { useNavigate } from "react-router-dom";
import { Button } from "../components/ui/button";
import { Input } from "../components/ui/input";
import { Label } from "../components/ui/label";
import { Select, SelectContent, SelectItem, SelectTrigger, SelectValue } from "../components/ui/select";
import axios from "axios";
import { API } from "../App";
import { BookOpen, Sparkles, Globe, Heart } from "lucide-react";
import { toast } from "sonner";

export default function Home() {
  const navigate = useNavigate();
  const [name, setName] = useState("");
  const [ageGroup, setAgeGroup] = useState("");
  const [language, setLanguage] = useState("sq");
  const [loading, setLoading] = useState(false);

  const handleStart = async () => {
    if (!name || !ageGroup) {
      toast.error(language === "sq" ? "Plotëso të gjitha fushat!" : "Fill all fields!");
      return;
    }

    setLoading(true);
    try {
      const response = await axios.post(`${API}/users`, {
        name,
        age_group: ageGroup,
        language
      });
      
      localStorage.setItem("albot_user", JSON.stringify(response.data));
      toast.success(language === "sq" ? "Mirë se vini!" : "Welcome!");
      navigate("/subjects");
    } catch (error) {
      console.error(error);
      toast.error(language === "sq" ? "Gabim në sistem" : "System error");
    }
    setLoading(false);
  };

  return (
    <div className="min-h-screen bg-gradient-to-br from-sky-100 via-blue-50 to-indigo-100">
      {/* Animated background elements */}
      <div className="absolute inset-0 overflow-hidden pointer-events-none">
        <div className="absolute top-20 left-10 w-64 h-64 bg-blue-200 rounded-full mix-blend-multiply filter blur-3xl opacity-30 animate-pulse"></div>
        <div className="absolute bottom-20 right-10 w-64 h-64 bg-purple-200 rounded-full mix-blend-multiply filter blur-3xl opacity-30 animate-pulse" style={{animationDelay: "1s"}}></div>
        <div className="absolute top-1/2 left-1/2 w-64 h-64 bg-pink-200 rounded-full mix-blend-multiply filter blur-3xl opacity-30 animate-pulse" style={{animationDelay: "2s"}}></div>
      </div>

      <div className="relative z-10 container mx-auto px-4 py-12">
        {/* Language Toggle */}
        <div className="flex justify-end mb-8">
          <div className="flex gap-2 bg-white rounded-full p-1 shadow-lg">
            <button
              data-testid="lang-sq-btn"
              onClick={() => setLanguage("sq")}
              className={`px-6 py-2 rounded-full font-semibold transition-all ${
                language === "sq"
                  ? "bg-gradient-to-r from-red-500 to-red-600 text-white shadow-md"
                  : "text-gray-600 hover:text-gray-900"
              }`}
            >
              🇦🇱 Shqip
            </button>
            <button
              data-testid="lang-en-btn"
              onClick={() => setLanguage("en")}
              className={`px-6 py-2 rounded-full font-semibold transition-all ${
                language === "en"
                  ? "bg-gradient-to-r from-blue-500 to-blue-600 text-white shadow-md"
                  : "text-gray-600 hover:text-gray-900"
              }`}
            >
              🇬🇧 English
            </button>
          </div>
        </div>

        {/* Hero Section */}
        <div className="max-w-4xl mx-auto text-center mb-16">
          <div className="mb-8 animate-bounce">
            <div className="inline-flex items-center justify-center w-24 h-24 bg-gradient-to-br from-blue-500 to-purple-600 rounded-3xl shadow-2xl">
              <BookOpen className="w-12 h-12 text-white" />
            </div>
          </div>
          
          <h1 className="text-5xl sm:text-6xl lg:text-7xl font-bold mb-6 animate-fadeIn" style={{fontFamily: 'Fredoka'}}>
            <span className="bg-gradient-to-r from-blue-600 via-purple-600 to-pink-600 bg-clip-text text-transparent">
              ALBOT EDU
            </span>
          </h1>
          
          <p className="text-xl sm:text-2xl text-gray-700 mb-4 animate-fadeIn" style={{animationDelay: "0.2s"}}>
            {language === "sq" 
              ? "Të rritemi me dije, të lidhemi me rrënjët 🇦🇱"
              : "Grow with knowledge, connect with roots 🇦🇱"
            }
          </p>
          
          <p className="text-base sm:text-lg text-gray-600 max-w-2xl mx-auto animate-fadeIn" style={{animationDelay: "0.4s"}}>
            {language === "sq"
              ? "Platforma moderne mësimore për të gjithë shqiptarët, kudo që janë!"
              : "Modern learning platform for all Albanians, wherever they are!"
            }
          </p>
        </div>

        {/* Features */}
        <div className="max-w-5xl mx-auto grid grid-cols-1 md:grid-cols-3 gap-6 mb-16">
          <div className="bg-white/80 backdrop-blur-sm p-6 rounded-2xl shadow-lg hover:shadow-xl transition-all animate-fadeIn" style={{animationDelay: "0.5s"}}>
            <div className="w-12 h-12 bg-gradient-to-br from-blue-400 to-blue-600 rounded-xl flex items-center justify-center mb-4">
              <Sparkles className="w-6 h-6 text-white" />
            </div>
            <h3 className="font-bold text-lg mb-2" style={{fontFamily: 'Fredoka'}}>
              {language === "sq" ? "Mësim me AI" : "AI-Powered Learning"}
            </h3>
            <p className="text-gray-600 text-sm">
              {language === "sq"
                ? "Feedback i personalizuar nga GPT-4o, Claude & Gemini"
                : "Personalized feedback from GPT-4o, Claude & Gemini"
              }
            </p>
          </div>

          <div className="bg-white/80 backdrop-blur-sm p-6 rounded-2xl shadow-lg hover:shadow-xl transition-all animate-fadeIn" style={{animationDelay: "0.6s"}}>
            <div className="w-12 h-12 bg-gradient-to-br from-purple-400 to-purple-600 rounded-xl flex items-center justify-center mb-4">
              <Globe className="w-6 h-6 text-white" />
            </div>
            <h3 className="font-bold text-lg mb-2" style={{fontFamily: 'Fredoka'}}>
              {language === "sq" ? "Për Të Gjitha Moshat" : "For All Ages"}
            </h3>
            <p className="text-gray-600 text-sm">
              {language === "sq"
                ? "Nga 3 vjeç deri në 18+ vjeç, për gjithë familjen"
                : "From 3 years to 18+ years, for the whole family"
              }
            </p>
          </div>

          <div className="bg-white/80 backdrop-blur-sm p-6 rounded-2xl shadow-lg hover:shadow-xl transition-all animate-fadeIn" style={{animationDelay: "0.7s"}}>
            <div className="w-12 h-12 bg-gradient-to-br from-pink-400 to-red-600 rounded-xl flex items-center justify-center mb-4">
              <Heart className="w-6 h-6 text-white" />
            </div>
            <h3 className="font-bold text-lg mb-2" style={{fontFamily: 'Fredoka'}}>
              {language === "sq" ? "Pako Diaspora" : "Diaspora Package"}
            </h3>
            <p className="text-gray-600 text-sm">
              {language === "sq"
                ? "Ruaj gjuhën dhe kulturën shqiptare kudo që je"
                : "Preserve Albanian language and culture wherever you are"
              }
            </p>
          </div>
        </div>

        {/* Registration Form */}
        <div className="max-w-md mx-auto bg-white rounded-3xl shadow-2xl p-8 animate-fadeIn" style={{animationDelay: "0.8s"}}>
          <h2 className="text-2xl font-bold mb-6 text-center" style={{fontFamily: 'Fredoka'}}>
            {language === "sq" ? "Fillo Tani!" : "Start Now!"}
          </h2>
          
          <div className="space-y-5">
            <div>
              <Label htmlFor="name" className="text-base font-semibold mb-2 block">
                {language === "sq" ? "Emri" : "Name"}
              </Label>
              <Input
                id="name"
                data-testid="name-input"
                placeholder={language === "sq" ? "Shkruaj emrin tënd..." : "Enter your name..."}
                value={name}
                onChange={(e) => setName(e.target.value)}
                className="h-12 text-base border-2 border-gray-200 focus:border-blue-500 rounded-xl"
              />
            </div>

            <div>
              <Label htmlFor="age-group" className="text-base font-semibold mb-2 block">
                {language === "sq" ? "Mosha" : "Age Group"}
              </Label>
              <Select onValueChange={setAgeGroup} value={ageGroup}>
                <SelectTrigger data-testid="age-select" className="h-12 text-base border-2 border-gray-200 rounded-xl">
                  <SelectValue placeholder={language === "sq" ? "Zgjidh moshën..." : "Select age..."} />
                </SelectTrigger>
                <SelectContent>
                  <SelectItem value="3-5">{language === "sq" ? "3-5 vjeç (Çerdhe)" : "3-5 years (Preschool)"}</SelectItem>
                  <SelectItem value="6-10">{language === "sq" ? "6-10 vjeç (Fillore)" : "6-10 years (Primary)"}</SelectItem>
                  <SelectItem value="11-14">{language === "sq" ? "11-14 vjeç (E mesme e ulët)" : "11-14 years (Middle School)"}</SelectItem>
                  <SelectItem value="15-18">{language === "sq" ? "15-18+ vjeç (E mesme e lartë)" : "15-18+ years (High School)"}</SelectItem>
                </SelectContent>
              </Select>
            </div>

            <Button
              data-testid="start-btn"
              onClick={handleStart}
              disabled={loading}
              className="w-full h-14 text-lg font-bold bg-gradient-to-r from-blue-500 via-purple-500 to-pink-500 hover:from-blue-600 hover:via-purple-600 hover:to-pink-600 text-white rounded-xl shadow-lg"
            >
              {loading ? (
                <span>{language === "sq" ? "Duke ngarkuar..." : "Loading..."}</span>
              ) : (
                <span className="flex items-center gap-2">
                  <Sparkles className="w-5 h-5" />
                  {language === "sq" ? "Fillo Aventurën!" : "Start Adventure!"}
                </span>
              )}
            </Button>
          </div>
        </div>

        {/* Footer Note */}
        <div className="max-w-2xl mx-auto mt-12 text-center text-gray-600 text-sm animate-fadeIn" style={{animationDelay: "1s"}}>
          <p>
            {language === "sq"
              ? "Krijuar me ❤️ nga Eni Dollashi për të gjithë shqiptarët e botës"
              : "Created with ❤️ by Eni Dollashi for all Albanians around the world"
            }
          </p>
        </div>
      </div>
    </div>
  );
}