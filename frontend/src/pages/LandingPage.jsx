import { useState, useEffect } from "react";
import { useNavigate } from "react-router-dom";
import { Button } from "../components/ui/button";
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from "../components/ui/card";
import { GraduationCap, School, Users, Globe, ArrowRight, BookOpen, Award, TrendingUp, Play, ChevronLeft, ChevronRight, CheckCircle, MessageSquare, Sparkles } from "lucide-react";
import { Accordion, AccordionContent, AccordionItem, AccordionTrigger } from "../components/ui/accordion";

export default function LandingPage() {
  const navigate = useNavigate();
  const [language, setLanguage] = useState("sq");
  const [hoveredRole, setHoveredRole] = useState(null);
  const [currentScreenshot, setCurrentScreenshot] = useState(0);

  const roles = [
    {
      id: "student",
      icon: GraduationCap,
      title_sq: "Student",
      title_en: "Student",
      description_sq: "Mëso, luaj dhe rritu me kurrikulën shqiptare",
      description_en: "Learn, play and grow with Albanian curriculum",
      color: "from-blue-500 to-blue-700",
      bgClass: "bg-gradient-to-br from-blue-50 via-purple-50 to-pink-50",
      bgEmojis: ["📚", "✏️", "🎨", "🔢", "🌟", "🎯", "🏆", "💡", "🚀", "⭐"],
      path: "/student/register"
    },
    {
      id: "teacher",
      icon: School,
      title_sq: "Mësues",
      title_en: "Teacher",
      description_sq: "Menaxho klasat, ndjek progresin dhe cakto detyra",
      description_en: "Manage classes, track progress and assign tasks",
      color: "from-indigo-500 to-indigo-700",
      bgClass: "bg-gradient-to-br from-slate-50 via-gray-50 to-blue-50",
      bgEmojis: ["📊", "📈", "📋", "✅", "👨‍🏫", "📖", "🎓", "💼"],
      path: "/teacher/login"
    },
    {
      id: "parent",
      icon: Users,
      title_sq: "Prind",
      title_en: "Parent",
      description_sq: "Monitoroni përparimin e fëmijës tuaj në kohë reale",
      description_en: "Monitor your child's progress in real-time",
      color: "from-emerald-500 to-emerald-700",
      bgClass: "bg-gradient-to-br from-emerald-50 via-teal-50 to-cyan-50",
      bgEmojis: ["👨‍👩‍👧", "❤️", "🏠", "📱", "👀", "🌱", "💚", "🤗"],
      path: "/parent"
    },
    {
      id: "diaspora",
      icon: Globe,
      title_sq: "Diaspora",
      title_en: "Diaspora",
      description_sq: "Ruaj gjuhën dhe kulturën shqiptare kudo që je",
      description_en: "Preserve Albanian language and culture wherever you are",
      color: "from-red-600 to-black",
      bgClass: "bg-red-600",
      bgWords: ["Mirëdita", "Familje", "Dashuri", "Shtëpi", "Shqipëri", "Shqiponjë", "Malësi", "Deti", "Liri", "Flamur", "Gjuhë", "Kulturë", "Histori", "Tradita", "Bukuri", "Zemër", "Ëndërr", "Urim", "Gëzuar"],
      path: "/diaspora"
    }
  ];

  const stats = [
    { icon: BookOpen, value: "25+", label_sq: "Njësi Kurrikule", label_en: "Curriculum Units", subtitle_sq: "(400+ kuize në plan)", subtitle_en: "(400+ quizzes planned)" },
    { icon: School, value: "6", label_sq: "Lëndë Zyrtare", label_en: "Official Subjects", subtitle_sq: "Sipas MASR", subtitle_en: "Per MASR" },
    { icon: Award, value: "4", label_sq: "Nivele Mosha", label_en: "Age Levels", subtitle_sq: "3-18+ vjeç", subtitle_en: "3-18+ years" },
    { icon: TrendingUp, value: "Klasa 4", label_sq: "E Plotë & Gati", label_en: "Complete & Ready", subtitle_sq: "Pilot aktiv", subtitle_en: "Active pilot" }
  ];

  const screenshots = [
    { title_sq: "Kurrikula e Plotë", title_en: "Full Curriculum", desc_sq: "25 njësi për Klasën 4", desc_en: "25 units for Grade 4" },
    { title_sq: "Kuiz Interaktiv", title_en: "Interactive Quiz", desc_sq: "Feedback i menjëhershëm", desc_en: "Instant feedback" },
    { title_sq: "Panel Mësuesi", title_en: "Teacher Dashboard", desc_sq: "Statistika & progres", desc_en: "Statistics & progress" },
    { title_sq: "Pyetje të Gabuara", title_en: "Wrong Answers", desc_sq: "Shpjegime të detajuara", desc_en: "Detailed explanations" }
  ];

  const testimonials = [
    {
      name: "Pranvera M.",
      role_sq: "Prindër, Tiranë",
      role_en: "Parent, Tirana",
      quote_sq: "Fëmija im mëson duke u argëtuar! Progresi është i dukshëm.",
      quote_en: "My child learns while having fun! Progress is visible.",
      rating: 5
    },
    {
      name: "Artan K.",
      role_sq: "Mësues Matematike",
      role_en: "Math Teacher",
      quote_sq: "Më lehtë të ndjek progresin e klasës. Sistemii është i shkëlqyer!",
      quote_en: "Easier to track class progress. The system is excellent!",
      rating: 5
    },
    {
      name: "Maria S.",
      role_sq: "Diaspora, New York",
      role_en: "Diaspora, New York",
      quote_sq: "Vajza ime po ruan gjuhën shqipe falë ALBOT EDU!",
      quote_en: "My daughter is preserving Albanian thanks to ALBOT EDU!",
      rating: 5
    }
  ];

  const faqs = [
    {
      q_sq: "A është falas ALBOT EDU?",
      q_en: "Is ALBOT EDU free?",
      a_sq: "Po! Për studentë individualë është falas gjatë fazës pilot. Shkollat mund të kërkojnë plan institucional me veçori shtesë.",
      a_en: "Yes! For individual students it's free during pilot phase. Schools can request institutional plan with additional features."
    },
    {
      q_sq: "Si funksionon për diasporën?",
      q_en: "How does it work for diaspora?",
      a_sq: "Kemi module të veçanta për ruajtjen e gjuhës shqipe: fjalor personal, figura kombëtare, lexime me audio. E aksesueshme kudo në botë!",
      a_en: "We have special modules for preserving Albanian: personal vocabulary, national figures, audio readings. Accessible worldwide!"
    },
    {
      q_sq: "Çfarë pajisje mbështet?",
      q_en: "What devices does it support?",
      a_sq: "Funksionon në të gjitha pajisjet: telefon, tablet, kompjuter. Si app ose në browser.",
      a_en: "Works on all devices: phone, tablet, computer. As app or in browser."
    },
    {
      q_sq: "Si regjistrohet shkolla?",
      q_en: "How does a school register?",
      a_sq: "Kontaktoni në info@albotedu.al për plan institucional. Ofrojmë trajnim falas dhe mbështetje të plotë.",
      a_en: "Contact info@albotedu.al for institutional plan. We offer free training and full support."
    }
  ];

  // Background based on hovered role
  const getBackgroundClass = () => {
    if (!hoveredRole) return "bg-gradient-to-br from-slate-50 via-blue-50 to-indigo-50";
    const role = roles.find(r => r.id === hoveredRole);
    return role?.bgClass || "bg-gradient-to-br from-slate-50 via-blue-50 to-indigo-50";
  };

  return (
    <div className={`min-h-screen transition-all duration-500 ${getBackgroundClass()}`}>
      {/* Dynamic Background Patterns */}
      {hoveredRole && (
        <div className="fixed inset-0 pointer-events-none overflow-hidden">
          {hoveredRole === 'diaspora' ? (
            // Albanian words for diaspora
            <div className="opacity-10">
              {roles.find(r => r.id === 'diaspora')?.bgWords?.map((word, i) => (
                <div
                  key={i}
                  className="absolute text-white font-bold text-6xl"
                  style={{
                    top: `${Math.random() * 100}%`,
                    left: `${Math.random() * 100}%`,
                    transform: `rotate(${Math.random() * 360}deg)`,
                    fontFamily: 'Fredoka'
                  }}
                >
                  {word}
                </div>
              ))}
            </div>
          ) : (
            // Emojis for other roles
            <div className="opacity-20">
              {roles.find(r => r.id === hoveredRole)?.bgEmojis?.map((emoji, i) => (
                <div
                  key={i}
                  className="absolute text-8xl animate-pulse"
                  style={{
                    top: `${(i * 17 + 10) % 90}%`,
                    left: `${(i * 23 + 5) % 90}%`,
                    animationDelay: `${i * 0.3}s`,
                    animationDuration: '3s'
                  }}
                >
                  {emoji}
                </div>
              ))}
            </div>
          )}
        </div>
      )}

      {/* Header */}
      <header className="bg-white/95 backdrop-blur-sm border-b border-gray-200 sticky top-0 z-50 shadow-sm">
        <div className="container mx-auto px-4 py-4">
          <div className="flex items-center justify-between">
            <div className="flex items-center gap-3">
              <div className="w-12 h-12 bg-gradient-to-br from-blue-600 to-purple-600 rounded-xl flex items-center justify-center shadow-lg">
                <BookOpen className="w-7 h-7 text-white" />
              </div>
              <div>
                <h1 className="text-2xl font-bold text-gray-900" style={{fontFamily: 'Fredoka'}}>ALBOT EDU</h1>
                <p className="text-xs text-gray-500">Ministria e Arsimit, Sportit dhe Rinisë (MASR)</p>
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

          {/* CTA Buttons */}
          <div className="flex gap-4 justify-center mb-12">
            <Button
              size="lg"
              className="h-14 px-8 text-lg bg-gradient-to-r from-blue-600 to-purple-600 hover:from-blue-700 hover:to-purple-700 text-white shadow-lg"
              onClick={() => navigate('/student/register')}
            >
              <Play className="w-5 h-5 mr-2" />
              {language === "sq" ? "Provo Demo" : "Try Demo"}
            </Button>
            <Button
              size="lg"
              variant="outline"
              className="h-14 px-8 text-lg border-2"
              onClick={() => navigate('/student/register')}
            >
              {language === "sq" ? "Fillo Tani" : "Start Now"}
            </Button>
          </div>

          {/* Stats */}
          <div className="grid grid-cols-2 md:grid-cols-4 gap-4 max-w-4xl mx-auto">
            {stats.map((stat, index) => {
              const Icon = stat.icon;
              return (
                <div key={index} className="bg-white/80 backdrop-blur-sm rounded-xl p-4 shadow-md border border-gray-100 hover:shadow-lg transition-shadow">
                  <Icon className="w-6 h-6 text-blue-600 mx-auto mb-2" />
                  <div className="text-2xl font-bold text-gray-900">{stat.value}</div>
                  <div className="text-sm font-semibold text-gray-700">{language === "sq" ? stat.label_sq : stat.label_en}</div>
                  <div className="text-xs text-gray-500 mt-1">{language === "sq" ? stat.subtitle_sq : stat.subtitle_en}</div>
                </div>
              );
            })}
          </div>
        </div>

        {/* AI Quiz Creator CTA */}
        <div className="max-w-4xl mx-auto mb-16">
          <Card className="bg-gradient-to-r from-purple-600 via-pink-600 to-blue-600 border-0 shadow-2xl overflow-hidden">
            <CardContent className="p-8 md:p-12 text-center text-white">
              <div className="text-7xl mb-4">🤖✨</div>
              <h2 className="text-4xl md:text-5xl font-black mb-4" style={{fontFamily: 'Fredoka'}}>
                {language === "sq" ? "Krijo Kuizin Tënd me AI!" : "Create Your Quiz with AI!"}
              </h2>
              <p className="text-xl mb-8 text-white/90">
                {language === "sq" 
                  ? "Inteligjenca Artificiale krijon kuize të personalizuara për çdo temë dhe nivel!" 
                  : "Artificial Intelligence creates personalized quizzes for any topic and level!"}
              </p>
              <Button
                onClick={() => navigate('/ai-quiz-creator')}
                className="h-16 px-12 text-2xl font-black bg-white text-purple-600 hover:bg-gray-100 shadow-xl"
              >
                <Sparkles className="w-6 h-6 mr-3" />
                {language === "sq" ? "Provo Tani Falas!" : "Try Now for Free!"}
              </Button>
              <p className="text-sm mt-4 text-white/80">
                {language === "sq" ? "✨ Pa regjistrim të nevojshëm" : "✨ No registration required"}
              </p>
            </CardContent>
          </Card>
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
                  onMouseEnter={() => setHoveredRole(role.id)}
                  onMouseLeave={() => setHoveredRole(null)}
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

      {/* Video/Screenshots Section */}
      <section id="video-section" className="bg-white py-16 border-y border-gray-200">
        <div className="container mx-auto px-4">
          <div className="max-w-5xl mx-auto">
            <h3 className="text-3xl font-bold text-center mb-4 text-gray-900" style={{fontFamily: 'Fredoka'}}>
              {language === "sq" ? "Shiko si Funksionon" : "See How It Works"}
            </h3>
            <p className="text-center text-gray-600 mb-12">
              {language === "sq" 
                ? "Një shikim i shpejtë në veçoritë kryesore të ALBOT EDU"
                : "A quick look at the main features of ALBOT EDU"
              }
            </p>
            
            {/* Video/Screenshot Section */}
            <div className="relative">
              {/* Actual Video Embed or Screenshot Carousel */}
              <div className="bg-gradient-to-br from-blue-500 to-purple-600 rounded-2xl overflow-hidden shadow-2xl">
                {/* Video Placeholder - Can be replaced with actual demo video */}
                <div className="aspect-video bg-gradient-to-br from-blue-600 to-purple-700 flex flex-col items-center justify-center text-white p-8">
                  <div className="text-8xl mb-6">🎬</div>
                  <h4 className="text-3xl font-bold mb-3">
                    {language === "sq" ? "Demo Video së Shpejti!" : "Demo Video Coming Soon!"}
                  </h4>
                  <p className="text-blue-100 text-lg mb-6">
                    {language === "sq" 
                      ? "Ndërkohë, eksploroni veçoritë e platformës duke klikuar butonin më poshtë"
                      : "Meanwhile, explore the platform features by clicking the button below"
                    }
                  </p>
                  <Button 
                    size="lg" 
                    className="bg-white text-blue-600 hover:bg-blue-50"
                    onClick={() => navigate('/student/register')}
                  >
                    <Play className="w-5 h-5 mr-2" />
                    {language === "sq" ? "Fillo Tani" : "Start Now"}
                  </Button>
                </div>
              </div>
              
              {/* Screenshot Carousel Below */}
              <div className="mt-8">
                <h5 className="text-xl font-semibold text-center mb-4 text-gray-700">
                  {language === "sq" ? "Shijoni disa nga veçoritë" : "Check out some features"}
                </h5>
                <div className="bg-white rounded-xl p-6 shadow-lg border border-gray-200">
                  <div className="text-6xl mb-3 text-center">
                    {currentScreenshot === 0 ? "📚" : currentScreenshot === 1 ? "🎯" : "📊"}
                  </div>
                  <h6 className="text-lg font-bold text-center mb-2 text-gray-900">
                    {screenshots[currentScreenshot][`title_${language}`]}
                  </h6>
                  <p className="text-center text-gray-600">
                    {screenshots[currentScreenshot][`desc_${language}`]}
                  </p>
                </div>
              </div>
              
              {/* Navigation */}
              <div className="flex justify-center gap-4 mt-6">
                <Button
                  variant="outline"
                  size="icon"
                  onClick={() => setCurrentScreenshot((prev) => (prev - 1 + screenshots.length) % screenshots.length)}
                >
                  <ChevronLeft className="w-4 h-4" />
                </Button>
                {screenshots.map((_, index) => (
                  <button
                    key={index}
                    onClick={() => setCurrentScreenshot(index)}
                    className={`w-3 h-3 rounded-full transition-all ${
                      currentScreenshot === index ? 'bg-blue-600 w-8' : 'bg-gray-300'
                    }`}
                  />
                ))}
                <Button
                  variant="outline"
                  size="icon"
                  onClick={() => setCurrentScreenshot((prev) => (prev + 1) % screenshots.length)}
                >
                  <ChevronRight className="w-4 h-4" />
                </Button>
              </div>
            </div>
          </div>
        </div>
      </section>

      {/* Features Section */}
      <section className="py-16">
        <div className="container mx-auto px-4">
          <div className="max-w-4xl mx-auto">
            <h3 className="text-3xl font-bold text-center mb-12 text-gray-900" style={{fontFamily: 'Fredoka'}}>
              {language === "sq" ? "Pse ALBOT EDU?" : "Why ALBOT EDU?"}
            </h3>
            
            <div className="grid md:grid-cols-3 gap-8">
              <div className="text-center">
                <div className="w-16 h-16 bg-blue-100 rounded-xl flex items-center justify-center mx-auto mb-4">
                  <CheckCircle className="w-8 h-8 text-blue-600" />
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
              
              {/* Times Table Rock Stars Feature */}
              <div className="text-center col-span-full md:col-span-1">
                <div className="w-16 h-16 bg-gradient-to-br from-pink-500 to-red-500 rounded-xl flex items-center justify-center mx-auto mb-4 animate-pulse">
                  <span className="text-4xl">🎸</span>
                </div>
                <h4 className="font-bold text-lg mb-2 text-transparent bg-clip-text bg-gradient-to-r from-pink-600 to-red-600">
                  Times Table Rock Stars
                </h4>
                <p className="text-gray-600 text-sm font-semibold">
                  {language === "sq"
                    ? "Mëso tabelën e shumëzimit duke u argëtuar! 🔥"
                    : "Learn multiplication tables with fun! 🔥"
                  }
                </p>
                <span className="inline-block mt-2 bg-red-100 text-red-600 px-3 py-1 rounded-full text-xs font-bold">
                  E RE!
                </span>
              </div>
            </div>
          </div>
        </div>
      </section>

      {/* Testimonials */}
      <section className="bg-white py-16 border-y border-gray-200">
        <div className="container mx-auto px-4">
          <div className="max-w-5xl mx-auto">
            <h3 className="text-3xl font-bold text-center mb-12 text-gray-900" style={{fontFamily: 'Fredoka'}}>
              {language === "sq" ? "Çfarë Thonë Përdoruesit" : "What Users Say"}
            </h3>
            
            <div className="grid md:grid-cols-3 gap-6">
              {testimonials.map((test, index) => (
                <Card key={index} className="border-2">
                  <CardHeader>
                    <div className="flex gap-1 mb-2">
                      {[...Array(test.rating)].map((_, i) => (
                        <span key={i} className="text-yellow-500">⭐</span>
                      ))}
                    </div>
                    <CardDescription className="text-base text-gray-700 italic">
                      "{language === "sq" ? test.quote_sq : test.quote_en}"
                    </CardDescription>
                  </CardHeader>
                  <CardContent>
                    <p className="font-semibold">{test.name}</p>
                    <p className="text-sm text-gray-600">{language === "sq" ? test.role_sq : test.role_en}</p>
                  </CardContent>
                </Card>
              ))}
            </div>
          </div>
        </div>
      </section>

      {/* FAQ Section */}
      <section className="py-16">
        <div className="container mx-auto px-4">
          <div className="max-w-3xl mx-auto">
            <h3 className="text-3xl font-bold text-center mb-12 text-gray-900" style={{fontFamily: 'Fredoka'}}>
              {language === "sq" ? "Pyetje të Shpeshta" : "Frequently Asked Questions"}
            </h3>
            
            <Accordion type="single" collapsible className="bg-white rounded-xl shadow-lg">
              {faqs.map((faq, index) => (
                <AccordionItem key={index} value={`item-${index}`}>
                  <AccordionTrigger className="px-6 text-left font-semibold hover:no-underline">
                    {language === "sq" ? faq.q_sq : faq.q_en}
                  </AccordionTrigger>
                  <AccordionContent className="px-6 text-gray-600">
                    {language === "sq" ? faq.a_sq : faq.a_en}
                  </AccordionContent>
                </AccordionItem>
              ))}
            </Accordion>
          </div>
        </div>
      </section>

      {/* Time Table Section */}
      <section className="bg-white py-16 border-y border-gray-200">
        <div className="container mx-auto px-4">
          <div className="max-w-5xl mx-auto">
            <h3 className="text-3xl font-bold text-center mb-4 text-gray-900" style={{fontFamily: 'Fredoka'}}>
              {language === "sq" ? "Orari Mësimor Zyrtar" : "Official School Timetable"}
            </h3>
            <p className="text-center text-gray-600 mb-12">
              {language === "sq" 
                ? "Bazuar në programin e Ministrisë së Arsimit, Sportit dhe Rinisë (MASR)"
                : "Based on the Ministry of Education, Sports and Youth (MASR) program"
              }
            </p>
            
            <div className="grid md:grid-cols-3 gap-6">
              {/* Grade 4 */}
              <Card className="border-2 hover:shadow-xl transition-shadow">
                <CardHeader className="bg-blue-50">
                  <CardTitle className="text-center">
                    {language === "sq" ? "Klasa 4" : "Grade 4"}
                  </CardTitle>
                  <CardDescription className="text-center">9-10 {language === "sq" ? "vjeç" : "years"}</CardDescription>
                </CardHeader>
                <CardContent className="pt-6">
                  <div className="space-y-2">
                    <div className="flex justify-between items-center py-2 border-b">
                      <span className="font-semibold">{language === "sq" ? "Gjuhë Shqipe" : "Albanian"}</span>
                      <span className="text-blue-600 font-bold">5 {language === "sq" ? "orë" : "hrs"}</span>
                    </div>
                    <div className="flex justify-between items-center py-2 border-b">
                      <span className="font-semibold">{language === "sq" ? "Matematikë" : "Math"}</span>
                      <span className="text-blue-600 font-bold">5 {language === "sq" ? "orë" : "hrs"}</span>
                    </div>
                    <div className="flex justify-between items-center py-2 border-b">
                      <span className="font-semibold">{language === "sq" ? "Shkencë" : "Science"}</span>
                      <span className="text-blue-600 font-bold">3 {language === "sq" ? "orë" : "hrs"}</span>
                    </div>
                    <div className="flex justify-between items-center py-2 border-b">
                      <span className="font-semibold">{language === "sq" ? "Histori" : "History"}</span>
                      <span className="text-blue-600 font-bold">2 {language === "sq" ? "orë" : "hrs"}</span>
                    </div>
                    <div className="flex justify-between items-center py-2 border-b">
                      <span className="font-semibold">{language === "sq" ? "Gjeografi" : "Geography"}</span>
                      <span className="text-blue-600 font-bold">2 {language === "sq" ? "orë" : "hrs"}</span>
                    </div>
                    <div className="flex justify-between items-center py-2 pt-4 border-t-2 border-blue-200">
                      <span className="font-bold">{language === "sq" ? "Total" : "Total"}</span>
                      <span className="text-blue-600 font-bold text-lg">24 {language === "sq" ? "orë/javë" : "hrs/week"}</span>
                    </div>
                  </div>
                </CardContent>
              </Card>

              {/* Grade 5 */}
              <Card className="border-2 hover:shadow-xl transition-shadow">
                <CardHeader className="bg-purple-50">
                  <CardTitle className="text-center">
                    {language === "sq" ? "Klasa 5" : "Grade 5"}
                  </CardTitle>
                  <CardDescription className="text-center">10-11 {language === "sq" ? "vjeç" : "years"}</CardDescription>
                </CardHeader>
                <CardContent className="pt-6">
                  <div className="space-y-2">
                    <div className="flex justify-between items-center py-2 border-b">
                      <span className="font-semibold">{language === "sq" ? "Gjuhë Shqipe" : "Albanian"}</span>
                      <span className="text-purple-600 font-bold">5 {language === "sq" ? "orë" : "hrs"}</span>
                    </div>
                    <div className="flex justify-between items-center py-2 border-b">
                      <span className="font-semibold">{language === "sq" ? "Matematikë" : "Math"}</span>
                      <span className="text-purple-600 font-bold">5 {language === "sq" ? "orë" : "hrs"}</span>
                    </div>
                    <div className="flex justify-between items-center py-2 border-b">
                      <span className="font-semibold">{language === "sq" ? "Shkencë" : "Science"}</span>
                      <span className="text-purple-600 font-bold">3 {language === "sq" ? "orë" : "hrs"}</span>
                    </div>
                    <div className="flex justify-between items-center py-2 border-b">
                      <span className="font-semibold">{language === "sq" ? "Anglisht" : "English"}</span>
                      <span className="text-purple-600 font-bold">3 {language === "sq" ? "orë" : "hrs"}</span>
                    </div>
                    <div className="flex justify-between items-center py-2 border-b">
                      <span className="font-semibold">{language === "sq" ? "Histori" : "History"}</span>
                      <span className="text-purple-600 font-bold">2 {language === "sq" ? "orë" : "hrs"}</span>
                    </div>
                    <div className="flex justify-between items-center py-2 pt-4 border-t-2 border-purple-200">
                      <span className="font-bold">{language === "sq" ? "Total" : "Total"}</span>
                      <span className="text-purple-600 font-bold text-lg">25 {language === "sq" ? "orë/javë" : "hrs/week"}</span>
                    </div>
                  </div>
                </CardContent>
              </Card>

              {/* Grade 6 */}
              <Card className="border-2 hover:shadow-xl transition-shadow">
                <CardHeader className="bg-green-50">
                  <CardTitle className="text-center">
                    {language === "sq" ? "Klasa 6" : "Grade 6"}
                  </CardTitle>
                  <CardDescription className="text-center">11-12 {language === "sq" ? "vjeç" : "years"}</CardDescription>
                </CardHeader>
                <CardContent className="pt-6">
                  <div className="space-y-2">
                    <div className="flex justify-between items-center py-2 border-b">
                      <span className="font-semibold">{language === "sq" ? "Gjuhë Shqipe" : "Albanian"}</span>
                      <span className="text-green-600 font-bold">5 {language === "sq" ? "orë" : "hrs"}</span>
                    </div>
                    <div className="flex justify-between items-center py-2 border-b">
                      <span className="font-semibold">{language === "sq" ? "Matematikë" : "Math"}</span>
                      <span className="text-green-600 font-bold">5 {language === "sq" ? "orë" : "hrs"}</span>
                    </div>
                    <div className="flex justify-between items-center py-2 border-b">
                      <span className="font-semibold">{language === "sq" ? "Biologji" : "Biology"}</span>
                      <span className="text-green-600 font-bold">2 {language === "sq" ? "orë" : "hrs"}</span>
                    </div>
                    <div className="flex justify-between items-center py-2 border-b">
                      <span className="font-semibold">{language === "sq" ? "Fizikë" : "Physics"}</span>
                      <span className="text-green-600 font-bold">2 {language === "sq" ? "orë" : "hrs"}</span>
                    </div>
                    <div className="flex justify-between items-center py-2 border-b">
                      <span className="font-semibold">{language === "sq" ? "Kimi" : "Chemistry"}</span>
                      <span className="text-green-600 font-bold">2 {language === "sq" ? "orë" : "hrs"}</span>
                    </div>
                    <div className="flex justify-between items-center py-2 pt-4 border-t-2 border-green-200">
                      <span className="font-bold">{language === "sq" ? "Total" : "Total"}</span>
                      <span className="text-green-600 font-bold text-lg">27 {language === "sq" ? "orë/javë" : "hrs/week"}</span>
                    </div>
                  </div>
                </CardContent>
              </Card>
            </div>

            <div className="mt-8 text-center">
              <Button
                variant="outline"
                size="lg"
                onClick={() => navigate('/teacher/curriculum')}
                className="border-2"
              >
                {language === "sq" ? "Shiko Kurrikulën e Plotë" : "View Full Curriculum"}
                <ArrowRight className="w-4 h-4 ml-2" />
              </Button>
            </div>
          </div>
        </div>
      </section>

      {/* CTA Banner */}
      <section className="bg-gradient-to-r from-red-600 to-black text-white py-16">
        <div className="container mx-auto px-4 text-center">
          <h3 className="text-3xl md:text-4xl font-bold mb-4" style={{fontFamily: 'Fredoka'}}>
            {language === "sq" ? "Gati për të Filluar?" : "Ready to Start?"}
          </h3>
          <p className="text-xl mb-8 text-red-100">
            {language === "sq"
              ? "Provo ALBOT EDU falas për 30 ditë. Zero risk."
              : "Try ALBOT EDU free for 30 days. Zero risk."
            }
          </p>
          <Button
            size="lg"
            className="h-16 px-12 text-lg bg-white text-red-600 hover:bg-gray-100 shadow-2xl font-bold"
            onClick={() => navigate('/student/register')}
          >
            {language === "sq" ? "Fillo Tani - Falas" : "Start Now - Free"}
          </Button>
        </div>
      </section>

      {/* Footer */}
      <footer className="bg-gray-900 text-white py-12">
        <div className="container mx-auto px-4">
          <div className="max-w-4xl mx-auto text-center">
            <div className="flex items-center justify-center gap-3 mb-6">
              <div className="w-10 h-10 bg-gradient-to-br from-blue-600 to-purple-600 rounded-xl flex items-center justify-center">
                <BookOpen className="w-6 h-6 text-white" />
              </div>
              <h3 className="text-2xl font-bold" style={{fontFamily: 'Fredoka'}}>ALBOT EDU</h3>
            </div>
            <p className="text-gray-400 text-sm mb-4">
              {language === "sq"
                ? "© 2025 ALBOT EDU. Krijuar me ❤️ nga Eni Dollashi për të gjithë shqiptarët e botës."
                : "© 2025 ALBOT EDU. Created with ❤️ by Eni Dollashi for all Albanians worldwide."
              }
            </p>
            <p className="text-gray-500 text-xs">
              {language === "sq" ? "Në bashkëpunim me MASR" : "In collaboration with MASR"}
            </p>
          </div>
        </div>
      </footer>
    </div>
  );
}