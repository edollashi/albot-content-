import { useState } from "react";
import { useNavigate } from "react-router-dom";
import { Button } from "@/components/ui/button";
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from "@/components/ui/card";
import { GraduationCap, School, Users, Globe, ArrowRight, BookOpen, Award, TrendingUp } from "lucide-react";

export default function LandingPage() {
  const navigate = useNavigate();
  const [language, setLanguage] = useState("sq");

  const roles = [
    {
      id: "student",
      icon: GraduationCap,
      title_sq: "Student",
      title_en: "Student",
      description_sq: "Mëso, luaj dhe rritu me kurrikulën shqiptare",
      description_en: "Learn, play and grow with Albanian curriculum",
      color: "from-blue-500 to-blue-700",
      path: "/student/register"
    },
    {
      id: "teacher",
      icon: School,
      title_sq: "Mësues",
      title_en: "Teacher",
      description_sq: "Menaxho klasat, ndjek progresin dhe cakto detyra",
      description_en: "Manage classes, track progress and assign tasks",
      color: "from-purple-500 to-purple-700",
      path: "/teacher/login"
    },
    {
      id: "parent",
      icon: Users,
      title_sq: "Prind",
      title_en: "Parent",
      description_sq: "Monitoroni përparimin e fëmijës tuaj në kohë reale",
      description_en: "Monitor your child's progress in real-time",
      color: "from-green-500 to-green-700",
      path: "/parent/login"
    },
    {
      id: "diaspora",
      icon: Globe,
      title_sq: "Diaspora",
      title_en: "Diaspora",
      description_sq: "Ruaj gjuhën dhe kulturën shqiptare kudo që je",
      description_en: "Preserve Albanian language and culture wherever you are",
      color: "from-red-500 to-red-700",
      path: "/diaspora/register"
    }
  ];

  const stats = [
    { icon: BookOpen, value: "400+", label_sq: "Kuize", label_en: "Quizzes" },
    { icon: School, value: "6", label_sq: "Lëndë", label_en: "Subjects" },
    { icon: Award, value: "4", label_sq: "Nivele", label_en: "Levels" },
    { icon: TrendingUp, value: "25+", label_sq: "Njësi", label_en: "Units" }
  ];

  return (
    <div className="min-h-screen bg-gradient-to-br from-slate-50 via-blue-50 to-indigo-50">
      {/* Header */}
      <header className="bg-white border-b border-gray-200 sticky top-0 z-50 shadow-sm">
        <div className="container mx-auto px-4 py-4">
          <div className="flex items-center justify-between">
            <div className="flex items-center gap-3">
              <div className="w-12 h-12 bg-gradient-to-br from-blue-600 to-purple-600 rounded-xl flex items-center justify-center shadow-lg">
                <BookOpen className="w-7 h-7 text-white" />
              </div>
              <div>
                <h1 className="text-2xl font-bold text-gray-900" style={{fontFamily: 'Fredoka'}}>ALBOT EDU</h1>
                <p className="text-xs text-gray-500">Ministria e Arsimit & Sportit</p>
              </div>
            </div>
            
            <div className="flex gap-2">
              <button
                onClick={() => setLanguage("sq")}
                className={`px-4 py-2 rounded-lg font-semibold text-sm transition-all ${
                  language === "sq"
                    ? "bg-blue-600 text-white shadow-md"
                    : "bg-gray-100 text-gray-600 hover:bg-gray-200"
                }`}
              >
                🇦🇱 Shqip
              </button>
              <button
                onClick={() => setLanguage("en")}
                className={`px-4 py-2 rounded-lg font-semibold text-sm transition-all ${
                  language === "en"
                    ? "bg-blue-600 text-white shadow-md"
                    : "bg-gray-100 text-gray-600 hover:bg-gray-200"
                }`}
              >
                🇬🇧 English
              </button>
            </div>
          </div>
        </div>
      </header>

      {/* Hero Section */}
      <section className="container mx-auto px-4 py-12 md:py-16">
        <div className="max-w-4xl mx-auto text-center mb-12">
          <h2 className="text-4xl md:text-5xl lg:text-6xl font-bold mb-6 leading-tight" style={{fontFamily: 'Fredoka'}}>
            <span className="text-gray-900">
              {language === "sq" ? "Platforma Mësimore" : "Educational Platform"}
            </span>
            <br />
            <span className="bg-gradient-to-r from-blue-600 via-purple-600 to-pink-600 bg-clip-text text-transparent">
              {language === "sq" ? "Për Të Gjithë Shqiptarët" : "For All Albanians"}
            </span>
          </h2>
          
          <p className="text-xl text-gray-600 mb-8 max-w-2xl mx-auto">
            {language === "sq"
              ? "Të rritemi me dije, të lidhemi me rrënjët. Kurrikulë zyrtare, mësim interaktiv, progres i matshëm."
              : "Grow with knowledge, connect with roots. Official curriculum, interactive learning, measurable progress."
            }
          </p>

          {/* Stats */}
          <div className="grid grid-cols-2 md:grid-cols-4 gap-4 max-w-3xl mx-auto">
            {stats.map((stat, index) => {
              const Icon = stat.icon;
              return (
                <div key={index} className="bg-white rounded-xl p-4 shadow-md border border-gray-100">
                  <Icon className="w-6 h-6 text-blue-600 mx-auto mb-2" />
                  <div className="text-2xl font-bold text-gray-900">{stat.value}</div>
                  <div className="text-sm text-gray-600">{language === "sq" ? stat.label_sq : stat.label_en}</div>
                </div>
              );
            })}
          </div>
        </div>

        {/* Role Selection Cards */}
        <div className="max-w-6xl mx-auto">
          <h3 className="text-2xl font-bold text-center mb-8 text-gray-900" style={{fontFamily: 'Fredoka'}}>
            {language === "sq" ? "Zgjidhni Rolin Tuaj" : "Choose Your Role"}
          </h3>
          
          <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-6">
            {roles.map((role, index) => {
              const Icon = role.icon;
              return (
                <Card
                  key={role.id}
                  data-testid={`role-card-${role.id}`}
                  className="group hover:shadow-2xl transition-all duration-300 cursor-pointer border-2 hover:border-blue-300 animate-fadeIn"
                  style={{animationDelay: `${index * 0.1}s`}}
                  onClick={() => navigate(role.path)}
                >
                  <CardHeader className="text-center pb-4">
                    <div className={`w-20 h-20 mx-auto mb-4 bg-gradient-to-br ${role.color} rounded-2xl flex items-center justify-center shadow-lg group-hover:scale-110 transition-transform`}>
                      <Icon className="w-10 h-10 text-white" />
                    </div>
                    <CardTitle className="text-xl" style={{fontFamily: 'Fredoka'}}>
                      {language === "sq" ? role.title_sq : role.title_en}
                    </CardTitle>
                  </CardHeader>
                  <CardContent>
                    <CardDescription className="text-center text-sm mb-4 h-12">
                      {language === "sq" ? role.description_sq : role.description_en}
                    </CardDescription>
                    <Button 
                      className="w-full bg-gradient-to-r from-gray-700 to-gray-900 hover:from-gray-800 hover:to-black text-white"
                      size="sm"
                    >
                      {language === "sq" ? "Hyr" : "Enter"}
                      <ArrowRight className="w-4 h-4 ml-2" />
                    </Button>
                  </CardContent>
                </Card>
              );
            })}
          </div>
        </div>
      </section>

      {/* Features Section */}
      <section className="bg-white py-16 border-y border-gray-200">
        <div className="container mx-auto px-4">
          <div className="max-w-4xl mx-auto">
            <h3 className="text-3xl font-bold text-center mb-12 text-gray-900" style={{fontFamily: 'Fredoka'}}>
              {language === "sq" ? "Pse ALBOT EDU?" : "Why ALBOT EDU?"}
            </h3>
            
            <div className="grid md:grid-cols-3 gap-8">
              <div className="text-center">
                <div className="w-16 h-16 bg-blue-100 rounded-xl flex items-center justify-center mx-auto mb-4">
                  <BookOpen className="w-8 h-8 text-blue-600" />
                </div>
                <h4 className="font-bold text-lg mb-2">
                  {language === "sq" ? "Kurrikulë Zyrtare" : "Official Curriculum"}
                </h4>
                <p className="text-gray-600 text-sm">
                  {language === "sq"
                    ? "Bazuar 100% në programin e MASR për Shqipërinë"
                    : "100% based on MASR program for Albania"
                  }
                </p>
              </div>

              <div className="text-center">
                <div className="w-16 h-16 bg-purple-100 rounded-xl flex items-center justify-center mx-auto mb-4">
                  <TrendingUp className="w-8 h-8 text-purple-600" />
                </div>
                <h4 className="font-bold text-lg mb-2">
                  {language === "sq" ? "Progres i Matshëm" : "Measurable Progress"}
                </h4>
                <p className="text-gray-600 text-sm">
                  {language === "sq"
                    ? "Ndjekje në kohë reale e performancës dhe arritjeve"
                    : "Real-time tracking of performance and achievements"
                  }
                </p>
              </div>

              <div className="text-center">
                <div className="w-16 h-16 bg-red-100 rounded-xl flex items-center justify-center mx-auto mb-4">
                  <Globe className="w-8 h-8 text-red-600" />
                </div>
                <h4 className="font-bold text-lg mb-2">
                  {language === "sq" ? "Për Diasporën" : "For Diaspora"}
                </h4>
                <p className="text-gray-600 text-sm">
                  {language === "sq"
                    ? "Module speciale për ruajtjen e gjuhës dhe kulturës"
                    : "Special modules to preserve language and culture"
                  }
                </p>
              </div>
            </div>
          </div>
        </div>
      </section>

      {/* Footer */}
      <footer className="bg-gray-900 text-white py-8">
        <div className="container mx-auto px-4 text-center">
          <p className="text-gray-400 text-sm">
            {language === "sq"
              ? "© 2025 ALBOT EDU. Krijuar me ❤️ nga Eni Dollashi për të gjithë shqiptarët e botës."
              : "© 2025 ALBOT EDU. Created with ❤️ by Eni Dollashi for all Albanians worldwide."
            }
          </p>
          <p className="text-gray-500 text-xs mt-2">
            {language === "sq" ? "Në bashkëpunim me MASR" : "In collaboration with MASR"}
          </p>
        </div>
      </footer>
    </div>
  );
}