import { useState } from "react";
import { useNavigate } from "react-router-dom";
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from "../components/ui/card";
import { Button } from "../components/ui/button";
import { Tabs, TabsContent, TabsList, TabsTrigger } from "../components/ui/tabs";
import { 
  Globe, Heart, BookOpen, Video, Users, Music,
  Flag, MapPin, MessageCircle, Calendar, Sparkles,
  Play, Download, Share2
} from "lucide-react";

export default function DiasporaHub() {
  const navigate = useNavigate();

  // Language Bridge Lessons - Multi-language support
  const [selectedLanguage, setSelectedLanguage] = useState("de"); // German by default
  const [selectedContent, setSelectedContent] = useState(null);
  const [showModal, setShowModal] = useState(false);
  
  // Greeting form state
  const [greetingForm, setGreetingForm] = useState({
    name: "",
    location: "",
    flag: "",
    message: ""
  });
  const [greetings, setGreetings] = useState([]);
  const [submittingGreeting, setSubmittingGreeting] = useState(false);
  
  const availableLanguages = [
    { code: "de", name: "Gjermanisht", flag: "🇩🇪", country: "Gjermani/Zvicër" },
    { code: "en", name: "Anglisht", flag: "🇬🇧", country: "UK/USA" },
    { code: "it", name: "Italisht", flag: "🇮🇹", country: "Itali/Zvicër" },
    { code: "fr", name: "Frëngjisht", flag: "🇫🇷", country: "Francë/Zvicër" },
    { code: "el", name: "Greqisht", flag: "🇬🇷", country: "Greqi" },
    { code: "sv", name: "Suedisht", flag: "🇸🇪", country: "Suedi" },
  ];

  // Handle greeting submission
  const handleGreetingSubmit = () => {
    if (!greetingForm.name || !greetingForm.location || !greetingForm.message) {
      alert("Ju lutem plotësoni të gjitha fushat!");
      return;
    }
    
    if (!greetingForm.flag) {
      alert("Ju lutem zgjidhni flamurin e vendit!");
      return;
    }

    setSubmittingGreeting(true);
    
    // Add greeting to local state (simulates posting)
    const newGreeting = {
      id: Date.now(),
      name: greetingForm.name,
      location: greetingForm.location,
      flag: greetingForm.flag,
      message: greetingForm.message,
      date: "Tani"
    };
    
    setGreetings([newGreeting, ...greetings]);
    
    // Reset form
    setGreetingForm({
      name: "",
      location: "",
      flag: "",
      message: ""
    });
    
    setSubmittingGreeting(false);
    
    // Show success message
    alert("✅ Përshëndetja juaj u postua me sukses! Faleminderit! 🎉");
  };

  const languageLessons = {
    de: [
      { id: 1, title: "Shqip ↔ Gjermanisht: Begrüßungen (Përshëndetje)", level: "Fillestare", icon: "👋", duration: "15 min", from: "Deutsch" },
      { id: 2, title: "Zahlen und Farben (Numrat dhe Ngjyrat)", level: "Fillestare", icon: "🔢", duration: "20 min", from: "Deutsch" },
      { id: 3, title: "Familie und Freunde (Familja dhe Miqtë)", level: "Mesatare", icon: "👨‍👩‍👧‍👦", duration: "25 min", from: "Deutsch" },
      { id: 4, title: "Essen und Trinken (Ushqimi dhe Pija)", level: "Mesatare", icon: "🍽️", duration: "20 min", from: "Deutsch" },
      { id: 5, title: "In der Schule (Në Shkollë)", level: "Mesatare", icon: "🏫", duration: "25 min", from: "Deutsch" },
      { id: 6, title: "Im Restaurant (Në Restoran)", level: "Avancuar", icon: "🗣️", duration: "30 min", from: "Deutsch" },
    ],
    en: [
      { id: 1, title: "Albanian ↔ English: Greetings (Përshëndetje)", level: "Fillestare", icon: "👋", duration: "15 min", from: "English" },
      { id: 2, title: "Numbers and Colors (Numrat dhe Ngjyrat)", level: "Fillestare", icon: "🔢", duration: "20 min", from: "English" },
      { id: 3, title: "Family and Friends (Familja dhe Miqtë)", level: "Mesatare", icon: "👨‍👩‍👧‍👦", duration: "25 min", from: "English" },
      { id: 4, title: "Food and Drinks (Ushqimi dhe Pija)", level: "Mesatare", icon: "🍽️", duration: "20 min", from: "English" },
      { id: 5, title: "At School (Në Shkollë)", level: "Mesatare", icon: "🏫", duration: "25 min", from: "English" },
      { id: 6, title: "At the Restaurant (Në Restoran)", level: "Avancuar", icon: "🗣️", duration: "30 min", from: "English" },
    ],
    it: [
      { id: 1, title: "Shqip ↔ Italiano: Saluti (Përshëndetje)", level: "Fillestare", icon: "👋", duration: "15 min", from: "Italiano" },
      { id: 2, title: "Numeri e Colori (Numrat dhe Ngjyrat)", level: "Fillestare", icon: "🔢", duration: "20 min", from: "Italiano" },
      { id: 3, title: "Famiglia e Amici (Familja dhe Miqtë)", level: "Mesatare", icon: "👨‍👩‍👧‍👦", duration: "25 min", from: "Italiano" },
      { id: 4, title: "Cibo e Bevande (Ushqimi dhe Pija)", level: "Mesatare", icon: "🍽️", duration: "20 min", from: "Italiano" },
      { id: 5, title: "A Scuola (Në Shkollë)", level: "Mesatare", icon: "🏫", duration: "25 min", from: "Italiano" },
      { id: 6, title: "Al Ristorante (Në Restoran)", level: "Avancuar", icon: "🗣️", duration: "30 min", from: "Italiano" },
    ],
    fr: [
      { id: 1, title: "Shqip ↔ Français: Salutations (Përshëndetje)", level: "Fillestare", icon: "👋", duration: "15 min", from: "Français" },
      { id: 2, title: "Nombres et Couleurs (Numrat dhe Ngjyrat)", level: "Fillestare", icon: "🔢", duration: "20 min", from: "Français" },
      { id: 3, title: "Famille et Amis (Familja dhe Miqtë)", level: "Mesatare", icon: "👨‍👩‍👧‍👦", duration: "25 min", from: "Français" },
      { id: 4, title: "Nourriture et Boissons (Ushqimi dhe Pija)", level: "Mesatare", icon: "🍽️", duration: "20 min", from: "Français" },
      { id: 5, title: "À l'École (Në Shkollë)", level: "Mesatare", icon: "🏫", duration: "25 min", from: "Français" },
      { id: 6, title: "Au Restaurant (Në Restoran)", level: "Avancuar", icon: "🗣️", duration: "30 min", from: "Français" },
    ],
    el: [
      { id: 1, title: "Shqip ↔ Ελληνικά: Χαιρετισμοί (Përshëndetje)", level: "Fillestare", icon: "👋", duration: "15 min", from: "Ελληνικά" },
      { id: 2, title: "Αριθμοί και Χρώματα (Numrat dhe Ngjyrat)", level: "Fillestare", icon: "🔢", duration: "20 min", from: "Ελληνικά" },
      { id: 3, title: "Οικογένεια και Φίλοι (Familja dhe Miqtë)", level: "Mesatare", icon: "👨‍👩‍👧‍👦", duration: "25 min", from: "Ελληνικά" },
      { id: 4, title: "Φαγητό και Ποτά (Ushqimi dhe Pija)", level: "Mesatare", icon: "🍽️", duration: "20 min", from: "Ελληνικά" },
      { id: 5, title: "Στο Σχολείο (Në Shkollë)", level: "Mesatare", icon: "🏫", duration: "25 min", from: "Ελληνικά" },
      { id: 6, title: "Στο Εστιατόριο (Në Restoran)", level: "Avancuar", icon: "🗣️", duration: "30 min", from: "Ελληνικά" },
    ],
    sv: [
      { id: 1, title: "Shqip ↔ Svenska: Hälsningar (Përshëndetje)", level: "Fillestare", icon: "👋", duration: "15 min", from: "Svenska" },
      { id: 2, title: "Siffror och Färger (Numrat dhe Ngjyrat)", level: "Fillestare", icon: "🔢", duration: "20 min", from: "Svenska" },
      { id: 3, title: "Familj och Vänner (Familja dhe Miqtë)", level: "Mesatare", icon: "👨‍👩‍👧‍👦", duration: "25 min", from: "Svenska" },
      { id: 4, title: "Mat och Dryck (Ushqimi dhe Pija)", level: "Mesatare", icon: "🍽️", duration: "20 min", from: "Svenska" },
      { id: 5, title: "I Skolan (Në Shkollë)", level: "Mesatare", icon: "🏫", duration: "25 min", from: "Svenska" },
      { id: 6, title: "På Restaurangen (Në Restoran)", level: "Avancuar", icon: "🗣️", duration: "30 min", from: "Svenska" },
    ]
  };

  const culturalContent = [
    { 
      id: 1, 
      title: "Gjergj Kastrioti Skënderbeu - Heroi Kombëtar", 
      type: "video", 
      thumbnail: "⚔️",
      duration: "15 min",
      views: "25.8K",
      description: "Jeta dhe lufta e Skënderbeut kundër Perandorisë Osmane",
      videoUrl: "https://www.youtube.com/embed/f5D43xX3Xlo",  // Dokumentar shqip për Skënderbeun
      fullContent: `
        <h2>Gjergj Kastrioti Skënderbeu (1405-1468)</h2>
        <p><strong>Heroi Kombëtar i Shqipërisë</strong></p>
        
        <h3>🏰 Jeta e Hershme</h3>
        <p>Gjergj Kastrioti lindi në Krujë rreth vitit 1405. Babai i tij, Gjon Kastrioti, ishte zotërues i principatës së Krujës. Në moshën 9 vjeçare, Skënderbeu u dërgua si peng në Perandorinë Osmane, ku mori arsimim ushtarak dhe u bë një nga komandantët më të dalluar.</p>
        
        <h3>⚔️ Kthimi dhe Lufta</h3>
        <p>Në vitin 1443, Skënderbeu u kthye në Shqipëri dhe organizoi rezistencën kundër Osmanëve. Ai pushtoi kështjellën e Krujës dhe mblodhi princat shqiptarë në Lezhë (1444) për të luftuar së bashku.</p>
        
        <h3>🛡️ 25 Vjet Rezistencë</h3>
        <ul>
          <li>Udhëhoqi 25 beteja të mëdha - fitoi 24 prej tyre</li>
          <li>Mbroi Evropën nga pushtimi osman</li>
          <li>Papa e quajti "Atleti i Krishtit"</li>
          <li>Mbretërit evropianë e respektonin thellësisht</li>
        </ul>
        
        <h3>🦅 Trashëgimia</h3>
        <p>Skënderbeu vdiq në 1468 në Lezhë. Pas vdekjes së tij, Kruja ra pas 12 vjet rezistence. Por emri i tij mbeti simbol i lirisë dhe rezistencës për shqiptarët përgjatë shekujve. Flamuri me shqiponjën dykrerëshe që ai përdorte, sot është flamuri kombëtar i Shqipërisë.</p>
        
        <h3>📚 Fakte Interesante</h3>
        <ul>
          <li>Emri "Skënderbeu" vjen nga turqishtja "İskender Bey" (Zoti Aleksandër)</li>
          <li>Helma e tij me kokën e dhisë dhe shqiponjën është simbol kombëtar</li>
          <li>Shakespeare e përmendi në veprën e tij</li>
          <li>Kështjella e Krujës sot është muze i kushtuar atij</li>
        </ul>
      `
    },
    { 
      id: 2, 
      title: "Nënë Tereza - Engjëlli i Mirësisë", 
      type: "video", 
      thumbnail: "👼",
      duration: "12 min",
      views: "18.5K",
      description: "Historia e Nënë Terezës nga Shkupi në botë",
      videoUrl: "https://www.youtube.com/embed/a8d5WMn1Lkg",  // Nënë Tereza: Historia (13 min)
      fullContent: `
        <h2>Nënë Tereza (1910-1997)</h2>
        <p><strong>Shenjta e Kalkutës - Shqiptarja që Ndryshoi Botën</strong></p>
        
        <h3>👶 Fillimi</h3>
        <p>Lindur si Anjezë Gonxhe Bojaxhiu në Shkup më 26 gusht 1910, në një familje shqiptare. Që në fëmijëri tregoi dashuri të madhe për të varfrit dhe të sëmurët.</p>
        
        <h3>🙏 Thirrja</h3>
        <p>Në moshën 18 vjeçare u bë murgeshë dhe shkoi në Indi. Në vitin 1948 mori lejen për të jetuar jashtë manastirit dhe për t'u shërbyer të varfërve në rrugët e Kalkutës.</p>
        
        <h3>💙 Vepra</h3>
        <ul>
          <li>Themeloi Misionaret e Bamirësisë (1950)</li>
          <li>Hapi shtëpi për të sëmurët, jetimët dhe të vdekurit</li>
          <li>Punoi me lebroze dhe njerëzit e braktisur</li>
          <li>Organizata e saj tani ka mbi 4,500 motra në 133 vende</li>
        </ul>
        
        <h3>🏆 Nderime</h3>
        <ul>
          <li>Çmimi Nobel për Paqe (1979)</li>
          <li>Medalja e Lirisë së SHBA (1985)</li>
          <li>Shpallur Shenjte nga Papa Françesku (2016)</li>
          <li>Konsiderohet një nga gratë më të mëdha të shekullit 20</li>
        </ul>
        
        <h3>💭 Fjalë të Saj</h3>
        <p><em>"Jo të gjithë mund të bëjmë gjëra të mëdha, por të gjithë mund të bëjmë gjëra të vogla me dashuri të madhe."</em></p>
        
        <p><em>"Fryti i dashurisë është shërbimi, fryti i shërbimit është paqja."</em></p>
      `
    },
    { 
      id: 3, 
      title: "Ismail Qemali dhe Pavarësia", 
      type: "video", 
      thumbnail: "🇦🇱",
      duration: "10 min",
      views: "14.2K",
      description: "28 Nëntor 1912 - Shpallja e Pavarësisë",
      videoUrl: "https://www.youtube.com/embed/sUDbXSTj8qI"
    },
    { 
      id: 4, 
      title: "Naim Frashëri - Poeti Kombëtar", 
      type: "video", 
      thumbnail: "📖",
      duration: "8 min",
      views: "12.7K",
      description: "Veprat dhe poezitë e Naim Frashërit",
      videoUrl: "https://www.youtube.com/embed/9aJtx477CWc"
    },
    { 
      id: 5, 
      title: "Fan Noli - Nje Figure e Madhe", 
      type: "video", 
      thumbnail: "🎓",
      duration: "12 min",
      views: "9.8K",
      description: "Politikani, shkrimtari dhe Kryeministri i parë demokrat",
      videoUrl: "https://www.youtube.com/embed/UdOsNXTa2dg"
    },
    { 
      id: 6, 
      title: "Pjeter Bogdani - Nena Shqipe", 
      type: "video", 
      thumbnail: "✍️",
      duration: "8 min",
      views: "7.2K",
      description: "Shkrimtari dhe teologu i shquar",
      videoUrl: "https://www.youtube.com/embed/GVwkEd2p9No"
    },
    { 
      id: 7, 
      title: "Gatimi: Si të Bësh Byrek", 
      type: "video", 
      thumbnail: "🥧",
      duration: "15 min",
      views: "28.1K",
      description: "Receta tradicionale shqiptare për byrek me spinaq",
      videoUrl: "https://www.youtube.com/embed/XyA_dIqc3xw"
    },
    { 
      id: 8, 
      title: "Kala e Krujës - Kështjella e Skënderbeut", 
      type: "video", 
      thumbnail: "🏰",
      duration: "10 min",
      views: "15.3K",
      description: "Udhëtim virtual në kështjellën historike të Krujës",
      videoUrl: "https://www.youtube.com/embed/BwMhggSIenU"
    },
    { 
      id: 9, 
      title: "Veshjet Tradicionale Shqiptare", 
      type: "video", 
      thumbnail: "👗",
      duration: "12 min",
      views: "11.2K",
      description: "Kostume tradicionale nga të gjitha rajonet",
      videoUrl: "https://www.youtube.com/embed/EzUNBF0F3ug"
    },
    { 
      id: 10, 
      title: "Festivali i Këngës - Historia", 
      type: "video", 
      thumbnail: "🎤",
      duration: "14 min",
      views: "19.7K",
      description: "Festivali më i madh muzikor në Shqipëri",
      videoUrl: "https://www.youtube.com/embed/ZYAELERjaUg"
    }
  ];

  // Traditional Costumes by Region with descriptions
  const traditionalCostumes = [
    {
      id: 1,
      region: "Tirana",
      name: "Veshja e Tiranës",
      description: "Karakterizohet nga ngjyra të ndritshme dhe qëndisje me fije ari. Xhubleta e bardhë me motive lulesh.",
      imageUrl: "https://images.unsplash.com/photo-1583556923722-4b0b8243c0e9?w=400",
      emoji: "🌸"
    },
    {
      id: 2,
      region: "Shkodra",
      name: "Veshja e Shkodrës",
      description: "E famshme për kapelen e lartë (plisi) dhe xhaketa me motiv gjeometrikë. Ngjyra kryesore: e zezë dhe e kuqe.",
      imageUrl: "https://images.unsplash.com/photo-1617137968427-85924c800a22?w=400",
      emoji: "⛰️"
    },
    {
      id: 3,
      region: "Gjirokastra",
      name: "Veshja e Gjirokastërtit",
      description: "Veshje e pasur me qëndisje të holla dhe fustanella e bardhë. E njohur për elegancën dhe stilin klasik.",
      imageUrl: "https://images.unsplash.com/photo-1595429342077-6d2ef3a9a6c0?w=400",
      emoji: "🏰"
    },
    {
      id: 4,
      region: "Korça",
      name: "Veshja e Korçës",
      description: "Karakterizohet nga shami me ngjyra të gjalla dhe jelek me qëndisje. Influenca ballkanike.",
      imageUrl: "https://images.unsplash.com/photo-1609709295948-17d77bd48f23?w=400",
      emoji: "🎨"
    },
    {
      id: 5,
      region: "Durrësi",
      name: "Veshja e Durrësit",
      description: "Veshje bregdetare me ngjyra të lehta - blu dhe e bardhë. E thjeshtë por elegante.",
      imageUrl: "https://images.unsplash.com/photo-1587402092301-725e37c70fd8?w=400",
      emoji: "🌊"
    },
    {
      id: 6,
      region: "Vlora",
      name: "Veshja e Vlorës",
      description: "E ngjashme me atë të Durrësit por me më shumë qëndisje. Simbolizon lidhjen me detin.",
      imageUrl: "https://images.unsplash.com/photo-1595429342077-6d2ef3a9a6c0?w=400",
      emoji: "⚓"
    },
    {
      id: 7,
      region: "Dibra",
      name: "Veshja e Dibrës",
      description: "Veshje malore me ngjyra të errëta dhe të pasura. Qëndisje të trasha me motive gjeometrike.",
      imageUrl: "https://images.unsplash.com/photo-1583556923722-4b0b8243c0e9?w=400",
      emoji: "🏔️"
    },
    {
      id: 8,
      region: "Lushnja",
      name: "Veshja e Myzeqesë",
      description: "Veshje fshati me ngjyra tokësore. E thjeshtë dhe funksionale për punë bujqësore.",
      imageUrl: "https://images.unsplash.com/photo-1617137968427-85924c800a22?w=400",
      emoji: "🌾"
    }
  ];

  const communityEvents = [
    { date: "15 Nëntor", title: "Dita e Alfabetit Shqip - Online Celebration", attendees: 234 },
    { date: "28 Nëntor", title: "Festa e Pavarësisë - Virtual Gathering", attendees: 456 },
    { date: "5 Dhjetor", title: "Mbrëmje me Tregime për Fëmijë", attendees: 89 },
  ];

  return (
    <div className="min-h-screen bg-gradient-to-br from-red-50 via-white to-red-50">
      {/* Hero Section */}
      <div className="bg-gradient-to-r from-red-600 to-black text-white">
        <div className="container mx-auto px-4 py-16">
          <div className="max-w-3xl">
            <div className="flex items-center gap-3 mb-4">
              <Flag className="w-12 h-12" />
              <h1 className="text-5xl font-bold" style={{fontFamily: 'Fredoka'}}>
                Diaspora Hub
              </h1>
            </div>
            <p className="text-xl text-red-100 mb-6">
              Lidhja jote me rrënjët - Mëso shqip, zbulo kulturën, lidhu me komunitetin
            </p>
            <div className="flex gap-4">
              <Button size="lg" variant="secondary" onClick={() => navigate("/subjects")}>
                <BookOpen className="w-5 h-5 mr-2" />
                Fillo Mësimin
              </Button>
              <Button size="lg" variant="outline" className="text-white border-white hover:bg-white/10">
                <Users className="w-5 h-5 mr-2" />
                Bashkohu Komunitetit
              </Button>
            </div>
          </div>
        </div>
      </div>

      <div className="container mx-auto px-4 py-12">
        {/* Stats Banner */}
        <div className="grid grid-cols-1 md:grid-cols-4 gap-4 mb-12">
          <Card>
            <CardContent className="pt-6 text-center">
              <div className="text-4xl font-bold text-red-600">2,500+</div>
              <div className="text-sm text-gray-600 mt-1">Nxënës Aktiv</div>
            </CardContent>
          </Card>
          <Card>
            <CardContent className="pt-6 text-center">
              <div className="text-4xl font-bold text-blue-600">50+</div>
              <div className="text-sm text-gray-600 mt-1">Video Mësimore</div>
            </CardContent>
          </Card>
          <Card>
            <CardContent className="pt-6 text-center">
              <div className="text-4xl font-bold text-green-600">30+</div>
              <div className="text-sm text-gray-600 mt-1">Vende (Shtete)</div>
            </CardContent>
          </Card>
          <Card>
            <CardContent className="pt-6 text-center">
              <div className="text-4xl font-bold text-purple-600">15</div>
              <div className="text-sm text-gray-600 mt-1">Ngjarje/Muaj</div>
            </CardContent>
          </Card>
        </div>

        <Tabs defaultValue="lessons" className="w-full">
          <TabsList className="grid w-full grid-cols-5">
            <TabsTrigger value="lessons">
              <BookOpen className="w-4 h-4 mr-2" />
              Mësime
            </TabsTrigger>
            <TabsTrigger value="culture">
              <Heart className="w-4 h-4 mr-2" />
              Kultura
            </TabsTrigger>
            <TabsTrigger value="community">
              <Users className="w-4 h-4 mr-2" />
              Komuniteti
            </TabsTrigger>
            <TabsTrigger value="greetings">
              <Globe className="w-4 h-4 mr-2" />
              Dritare Lidhëse
            </TabsTrigger>
            <TabsTrigger value="resources">
              <Download className="w-4 h-4 mr-2" />
              Burime
            </TabsTrigger>
          </TabsList>

          {/* Language Lessons Tab */}
          <TabsContent value="lessons">
            {/* Language Selector */}
            <Card className="mb-6 bg-gradient-to-r from-blue-50 to-purple-50">
              <CardContent className="pt-6">
                <h3 className="font-semibold text-lg mb-4">Zgjidh gjuhën që flet në vendin ku jeton:</h3>
                <div className="grid grid-cols-2 md:grid-cols-3 lg:grid-cols-6 gap-3">
                  {availableLanguages.map(lang => (
                    <button
                      key={lang.code}
                      onClick={() => setSelectedLanguage(lang.code)}
                      className={`p-4 border-2 rounded-lg transition hover:shadow-md ${
                        selectedLanguage === lang.code 
                          ? 'border-blue-500 bg-blue-50' 
                          : 'border-gray-200 bg-white'
                      }`}
                    >
                      <div className="text-4xl mb-2">{lang.flag}</div>
                      <div className="font-semibold text-sm">{lang.name}</div>
                      <div className="text-xs text-gray-600 mt-1">{lang.country}</div>
                    </button>
                  ))}
                </div>
              </CardContent>
            </Card>

            <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
              {languageLessons[selectedLanguage].map(lesson => (
                <Card key={lesson.id} className="hover:shadow-lg transition cursor-pointer">
                  <CardHeader>
                    <div className="flex items-start justify-between">
                      <div className="text-5xl mb-3">{lesson.icon}</div>
                      {lesson.completed && (
                        <div className="bg-green-100 text-green-800 text-xs px-2 py-1 rounded-full">
                          ✓ Plotësuar
                        </div>
                      )}
                    </div>
                    <CardTitle className="text-lg">{lesson.title}</CardTitle>
                    <CardDescription>
                      <div className="flex items-center justify-between mt-2">
                        <span className="text-sm">{lesson.level}</span>
                        <span className="text-sm flex items-center gap-1">
                          <Video className="w-3 h-3" />
                          {lesson.duration}
                        </span>
                      </div>
                    </CardDescription>
                  </CardHeader>
                  <CardContent>
                    <Button 
                      className="w-full" 
                      variant={lesson.completed ? "outline" : "default"}
                      onClick={() => {
                        // Create a demo user for diaspora if not exists
                        let user = JSON.parse(localStorage.getItem("albot_user") || "{}");
                        if (!user.id) {
                          user = {
                            id: "diaspora-user-" + Date.now(),
                            name: "Diaspora Student",
                            age_group: null, // No age group filtering for diaspora
                            language: selectedLanguage || "sq"
                          };
                          localStorage.setItem("albot_user", JSON.stringify(user));
                        }
                        
                        // Navigate directly to modules for the appropriate quiz
                        // Map each lesson to its specific module
                        const lessonModuleMap = {
                          1: "colors",  // Numbers & Colors
                          2: "colors",  // Colors & Shapes
                          3: "diaspora_family",  // Family & Friends
                          4: "diaspora_food",  // Food & Drinks
                          5: "diaspora_school",  // At School
                          6: "diaspora_restaurant"  // At Restaurant
                        };
                        
                        const moduleId = lessonModuleMap[lesson.id] || "colors";
                        navigate(`/module/${moduleId}?userId=${user.id}`);
                      }}
                    >
                      {lesson.completed ? "Shiko Përsëri" : "Fillo Mësimin"}
                    </Button>
                  </CardContent>
                </Card>
              ))}
            </div>
          </TabsContent>

          {/* Cultural Content Tab */}
          <TabsContent value="culture">
            <div className="space-y-6">
              <Card className="bg-gradient-to-r from-red-600 to-black text-white">
                <CardContent className="pt-6">
                  <div className="flex items-center gap-4">
                    <Sparkles className="w-12 h-12" />
                    <div>
                      <h3 className="text-2xl font-bold mb-2">Zbulo Kulturën Shqiptare</h3>
                      <p className="text-red-100">Video, audio dhe artikuj për të njohur traditat, historinë dhe artin shqiptar</p>
                    </div>
                  </div>
                </CardContent>
              </Card>

              <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
                {culturalContent.map(content => (
                  <Card 
                    key={content.id} 
                    className="hover:shadow-lg transition cursor-pointer"
                    onClick={() => {
                      setSelectedContent(content);
                      setShowModal(true);
                    }}
                  >
                    <CardContent className="pt-6">
                      <div className="flex gap-4">
                        <div className="text-6xl">{content.thumbnail}</div>
                        <div className="flex-1">
                          <h3 className="font-bold text-lg mb-2">{content.title}</h3>
                          <p className="text-sm text-gray-600 mb-2">{content.description}</p>
                          <div className="flex items-center gap-4 text-sm text-gray-600 mb-3">
                            <span className="flex items-center gap-1">
                              {content.type === 'video' ? <Video className="w-3 h-3" /> : 
                               content.type === 'audio' ? <Music className="w-3 h-3" /> :
                               <BookOpen className="w-3 h-3" />}
                              {content.duration}
                            </span>
                            <span>{content.views} shikime</span>
                          </div>
                          <Button size="sm">
                            <Play className="w-4 h-4 mr-2" />
                            Shiko Tani
                          </Button>
                        </div>
                      </div>
                    </CardContent>
                  </Card>
                ))}
              </div>

              {/* Traditional Costumes Section */}
              <div className="mt-12">
                <Card className="bg-gradient-to-r from-purple-600 to-pink-600 text-white mb-6">
                  <CardContent className="pt-6">
                    <div className="flex items-center gap-4">
                      <div className="text-6xl">👗</div>
                      <div>
                        <h3 className="text-2xl font-bold mb-2">Veshjet Tradicionale Shqiptare</h3>
                        <p className="text-purple-100">Zbuloni bukurinë dhe diversitetin e kostumeve nga çdo krahinë e Shqipërisë</p>
                      </div>
                    </div>
                  </CardContent>
                </Card>

                <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-6">
                  {traditionalCostumes.map(costume => (
                    <Card 
                      key={costume.id} 
                      className="hover:shadow-xl transition-all hover:-translate-y-1 overflow-hidden"
                    >
                      <div className="relative h-48 bg-gradient-to-br from-gray-100 to-gray-200">
                        <img 
                          src={costume.imageUrl} 
                          alt={costume.name}
                          className="w-full h-full object-cover"
                          onError={(e) => {
                            e.target.src = 'https://images.unsplash.com/photo-1583556923722-4b0b8243c0e9?w=400';
                          }}
                        />
                        <div className="absolute top-2 right-2 bg-white rounded-full w-12 h-12 flex items-center justify-center text-2xl shadow-lg">
                          {costume.emoji}
                        </div>
                      </div>
                      <CardContent className="pt-4">
                        <div className="mb-2">
                          <span className="text-xs font-semibold text-purple-600 bg-purple-50 px-2 py-1 rounded-full">
                            {costume.region}
                          </span>
                        </div>
                        <h4 className="font-bold text-lg mb-2">{costume.name}</h4>
                        <p className="text-sm text-gray-600">{costume.description}</p>
                      </CardContent>
                    </Card>
                  ))}
                </div>
              </div>
            </div>
          </TabsContent>

          {/* Community Tab */}
          <TabsContent value="community">
            <div className="grid grid-cols-1 lg:grid-cols-3 gap-6">
              <div className="lg:col-span-2 space-y-6">
                <Card>
                  <CardHeader>
                    <CardTitle className="flex items-center gap-2">
                      <Calendar className="w-5 h-5" />
                      Ngjarje të Ardhshme
                    </CardTitle>
                    <CardDescription>Bashkohu me shqiptarët në mbarë botën</CardDescription>
                  </CardHeader>
                  <CardContent>
                    <div className="space-y-4">
                      {communityEvents.map((event, idx) => (
                        <div key={idx} className="p-4 border rounded-lg hover:bg-gray-50 cursor-pointer">
                          <div className="flex items-start justify-between">
                            <div>
                              <div className="font-semibold text-lg">{event.title}</div>
                              <div className="text-sm text-gray-600 mt-1">{event.date}</div>
                            </div>
                            <div className="text-right">
                              <div className="text-sm text-gray-600">{event.attendees} të regjistruar</div>
                              <Button size="sm" className="mt-2">Regjistrohu</Button>
                            </div>
                          </div>
                        </div>
                      ))}
                    </div>
                  </CardContent>
                </Card>

                <Card>
                  <CardHeader>
                    <CardTitle className="flex items-center gap-2">
                      <MessageCircle className="w-5 h-5" />
                      Forum i Diasporës
                    </CardTitle>
                  </CardHeader>
                  <CardContent>
                    <div className="space-y-3">
                      <div className="p-4 border rounded-lg">
                        <div className="flex items-start gap-3">
                          <div className="text-2xl">👤</div>
                          <div className="flex-1">
                            <div className="font-semibold">Arta K. - New York</div>
                            <p className="text-sm text-gray-600 mt-1">
                              "Si mund t'i mësoj fëmijëve të mi shqip kur jetojmë jashtë?"
                            </p>
                            <div className="flex gap-3 mt-2 text-xs text-gray-500">
                              <span>23 përgjigje</span>
                              <span>2 orë më parë</span>
                            </div>
                          </div>
                        </div>
                      </div>
                      <div className="p-4 border rounded-lg">
                        <div className="flex items-start gap-3">
                          <div className="text-2xl">👤</div>
                          <div className="flex-1">
                            <div className="font-semibold">Genti M. - London</div>
                            <p className="text-sm text-gray-600 mt-1">
                              "Receta tradicionale që fëmijët e duan!"
                            </p>
                            <div className="flex gap-3 mt-2 text-xs text-gray-500">
                              <span>45 përgjigje</span>
                              <span>5 orë më parë</span>
                            </div>
                          </div>
                        </div>
                      </div>
                    </div>
                    <Button className="w-full mt-4" variant="outline">
                      Shiko të Gjitha
                    </Button>
                  </CardContent>
                </Card>
              </div>

              <div className="space-y-6">
                <Card className="bg-gradient-to-br from-red-50 to-orange-50">
                  <CardHeader>
                    <CardTitle className="flex items-center gap-2">
                      <MapPin className="w-5 h-5 text-red-600" />
                      Komunitetet
                    </CardTitle>
                  </CardHeader>
                  <CardContent>
                    <div className="space-y-2 text-sm">
                      <div className="flex justify-between p-2 hover:bg-white rounded">
                        <span>🇺🇸 USA</span>
                        <span className="font-semibold">850 anëtarë</span>
                      </div>
                      <div className="flex justify-between p-2 hover:bg-white rounded">
                        <span>🇬🇧 UK</span>
                        <span className="font-semibold">620 anëtarë</span>
                      </div>
                      <div className="flex justify-between p-2 hover:bg-white rounded">
                        <span>🇩🇪 Germany</span>
                        <span className="font-semibold">540 anëtarë</span>
                      </div>
                      <div className="flex justify-between p-2 hover:bg-white rounded">
                        <span>🇮🇹 Italy</span>
                        <span className="font-semibold">490 anëtarë</span>
                      </div>
                      <div className="flex justify-between p-2 hover:bg-white rounded">
                        <span>🇨🇭 Switzerland</span>
                        <span className="font-semibold">320 anëtarë</span>
                      </div>
                    </div>
                  </CardContent>
                </Card>

                <Card>
                  <CardHeader>
                    <CardTitle>Success Stories</CardTitle>
                  </CardHeader>
                  <CardContent>
                    <div className="space-y-3">
                      <div className="p-3 bg-green-50 border border-green-200 rounded-lg">
                        <div className="text-sm font-semibold mb-1">Maria - Toronto 🇨🇦</div>
                        <p className="text-xs text-gray-700">
                          "Vajza ime 7-vjeçare tani flet shqip rrjedhshëm falë ALBOT EDU!"
                        </p>
                      </div>
                      <div className="p-3 bg-blue-50 border border-blue-200 rounded-lg">
                        <div className="text-sm font-semibold mb-1">Arben - Sydney 🇦🇺</div>
                        <p className="text-xs text-gray-700">
                          "Fëmijët e mi kanë lidhje më të fortë me kulturën tonë!"
                        </p>
                      </div>
                    </div>
                  </CardContent>
                </Card>
              </div>
            </div>
          </TabsContent>

          {/* Greetings Wall - Dritare Lidhëse */}
          <TabsContent value="greetings">
            <Card className="mb-6 bg-gradient-to-r from-red-500 via-black to-red-500 text-white">
              <CardHeader>
                <CardTitle className="text-2xl flex items-center gap-3">
                  <Globe className="w-8 h-8" />
                  Dritare Lidhëse - Përshëndetje nga Bota! 🌍
                </CardTitle>
                <CardDescription className="text-white/90 text-lg">
                  Shqiptarët e diasporës përshëndesin në gjuhën e rrënjëve! Trego botës që ke mësuar shqip! 🇦🇱
                </CardDescription>
              </CardHeader>
            </Card>

            {/* Add Your Greeting Form */}
            <Card className="mb-8 border-4 border-red-200 bg-gradient-to-br from-red-50 to-pink-50">
              <CardHeader>
                <CardTitle className="flex items-center gap-2">
                  <MessageCircle className="w-6 h-6 text-red-600" />
                  Shto Përshëndetjen Tënde! 📝
                </CardTitle>
                <CardDescription>
                  Përshëndete në shqip dhe trego se nga e cila pjesë e botës je!
                </CardDescription>
              </CardHeader>
              <CardContent>
                <div className="space-y-4">
                  <div>
                    <label className="block text-sm font-semibold mb-2">Emri Juaj</label>
                    <input
                      type="text"
                      placeholder="p.sh. Elira"
                      value={greetingForm.name}
                      onChange={(e) => setGreetingForm({...greetingForm, name: e.target.value})}
                      className="w-full px-4 py-2 border-2 border-red-200 rounded-lg focus:border-red-500 focus:outline-none"
                    />
                  </div>
                  <div>
                    <label className="block text-sm font-semibold mb-2">Vendi/Qyteti</label>
                    <input
                      type="text"
                      placeholder="p.sh. Cyrih, Zvicër"
                      value={greetingForm.location}
                      onChange={(e) => setGreetingForm({...greetingForm, location: e.target.value})}
                      className="w-full px-4 py-2 border-2 border-red-200 rounded-lg focus:border-red-500 focus:outline-none"
                    />
                  </div>
                  <div>
                    <label className="block text-sm font-semibold mb-2">Flamuri i Vendit {greetingForm.flag && `(Zgjedhur: ${greetingForm.flag})`}</label>
                    <div className="grid grid-cols-8 gap-2">
                      {["🇨🇭", "🇩🇪", "🇮🇹", "🇫🇷", "🇬🇧", "🇺🇸", "🇨🇦", "🇦🇺", "🇸🇪", "🇳🇴", "🇬🇷", "🇧🇪", "🇦🇹", "🇳🇱", "🇪🇸", "🇵🇹"].map(flag => (
                        <button
                          key={flag}
                          type="button"
                          onClick={() => setGreetingForm({...greetingForm, flag: flag})}
                          className={`text-4xl hover:scale-125 transition p-2 hover:bg-red-100 rounded-lg ${greetingForm.flag === flag ? 'bg-red-200 ring-2 ring-red-500' : ''}`}
                        >
                          {flag}
                        </button>
                      ))}
                    </div>
                  </div>
                  <div>
                    <label className="block text-sm font-semibold mb-2">Mesazhi Juaj në Shqip 🇦🇱</label>
                    <textarea
                      placeholder="p.sh. Përshëndetje nga Zvicra! Unë mësova shqip dhe jam shumë krenar/e! Të lumtë të gjithë që mësojnë gjuhën tonë të bukur! 🇦🇱❤️"
                      value={greetingForm.message}
                      onChange={(e) => setGreetingForm({...greetingForm, message: e.target.value})}
                      className="w-full px-4 py-3 border-2 border-red-200 rounded-lg focus:border-red-500 focus:outline-none"
                      rows="4"
                    />
                  </div>
                  <Button 
                    className="w-full py-6 text-lg bg-gradient-to-r from-red-600 to-red-800 hover:from-red-700 hover:to-red-900"
                    onClick={handleGreetingSubmit}
                    disabled={submittingGreeting}
                  >
                    <Sparkles className="w-5 h-5 mr-2" />
                    {submittingGreeting ? "Duke postuar..." : "Posto Përshëndetjen! 🎉"}
                  </Button>
                </div>
              </CardContent>
            </Card>

            {/* Greetings Wall - Sample Messages */}
            <div className="mb-6">
              <h3 className="text-2xl font-bold mb-4 flex items-center gap-2">
                <Globe className="w-6 h-6 text-red-600" />
                Përshëndetjet e Diasporës 🌍
              </h3>
              <p className="text-gray-600 mb-6">
                Mbi 2,500 fëmijë nga 30+ vende kanë mësuar shqip! Këto janë disa nga përshëndjet e tyre:
              </p>
            </div>

            {/* Sample Greetings Grid */}
            <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
              {/* Greeting 1 - Switzerland */}
              <Card className="border-2 border-red-200 hover:shadow-xl transition">
                <CardHeader className="pb-3">
                  <div className="flex items-center justify-between mb-2">
                    <div className="flex items-center gap-2">
                      <div className="text-5xl">🇨🇭</div>
                      <div>
                        <div className="font-bold">Elira K.</div>
                        <div className="text-sm text-gray-600">Cyrih, Zvicër</div>
                      </div>
                    </div>
                    <div className="text-2xl">🇦🇱</div>
                  </div>
                </CardHeader>
                <CardContent>
                  <p className="text-gray-700 italic">
                    "Përshëndetje nga Cyrih! Unë jam 9 vjeç dhe po mësoj shqip çdo javë. Më pëlqen shumë! 🎉 Faleminderit për këtë app të mrekullueshëm!"
                  </p>
                  <div className="mt-4 flex items-center gap-2 text-sm text-gray-500">
                    <Calendar className="w-4 h-4" />
                    <span>2 ditë më parë</span>
                  </div>
                </CardContent>
              </Card>

              {/* Greeting 2 - Germany */}
              <Card className="border-2 border-red-200 hover:shadow-xl transition">
                <CardHeader className="pb-3">
                  <div className="flex items-center justify-between mb-2">
                    <div className="flex items-center gap-2">
                      <div className="text-5xl">🇩🇪</div>
                      <div>
                        <div className="font-bold">Ardit M.</div>
                        <div className="text-sm text-gray-600">Berlin, Gjermani</div>
                      </div>
                    </div>
                    <div className="text-2xl">🇦🇱</div>
                  </div>
                </CardHeader>
                <CardContent>
                  <p className="text-gray-700 italic">
                    "Tungjatjeta nga Berlini! Jam shumë krenar që di të flas shqip. Gjyshja ime është shumë e lumtur! ❤️🇦🇱"
                  </p>
                  <div className="mt-4 flex items-center gap-2 text-sm text-gray-500">
                    <Calendar className="w-4 h-4" />
                    <span>5 ditë më parë</span>
                  </div>
                </CardContent>
              </Card>

              {/* Greeting 3 - Italy */}
              <Card className="border-2 border-red-200 hover:shadow-xl transition">
                <CardHeader className="pb-3">
                  <div className="flex items-center justify-between mb-2">
                    <div className="flex items-center gap-2">
                      <div className="text-5xl">🇮🇹</div>
                      <div>
                        <div className="font-bold">Sara & Luca D.</div>
                        <div className="text-sm text-gray-600">Milano, Itali</div>
                      </div>
                    </div>
                    <div className="text-2xl">🇦🇱</div>
                  </div>
                </CardHeader>
                <CardContent>
                  <p className="text-gray-700 italic">
                    "Ciao dhe Përshëndetje! Ne jemi binjakë dhe po mësojmë shqip së bashku. Shumë argëtues! 🎈"
                  </p>
                  <div className="mt-4 flex items-center gap-2 text-sm text-gray-500">
                    <Calendar className="w-4 h-4" />
                    <span>1 javë më parë</span>
                  </div>
                </CardContent>
              </Card>

              {/* Greeting 4 - USA */}
              <Card className="border-2 border-red-200 hover:shadow-xl transition">
                <CardHeader className="pb-3">
                  <div className="flex items-center justify-between mb-2">
                    <div className="flex items-center gap-2">
                      <div className="text-5xl">🇺🇸</div>
                      <div>
                        <div className="font-bold">Andi R.</div>
                        <div className="text-sm text-gray-600">New York, USA</div>
                      </div>
                    </div>
                    <div className="text-2xl">🇦🇱</div>
                  </div>
                </CardHeader>
                <CardContent>
                  <p className="text-gray-700 italic">
                    "Hello nga New York! Unë jetoj në Amerikë por flas shqip çdo ditë me prindërit. Shqipëria është e bukur! 🦅"
                  </p>
                  <div className="mt-4 flex items-center gap-2 text-sm text-gray-500">
                    <Calendar className="w-4 h-4" />
                    <span>1 javë më parë</span>
                  </div>
                </CardContent>
              </Card>

              {/* Greeting 5 - Sweden */}
              <Card className="border-2 border-red-200 hover:shadow-xl transition">
                <CardHeader className="pb-3">
                  <div className="flex items-center justify-between mb-2">
                    <div className="flex items-center gap-2">
                      <div className="text-5xl">🇸🇪</div>
                      <div>
                        <div className="font-bold">Besnik F.</div>
                        <div className="text-sm text-gray-600">Stockholm, Suedi</div>
                      </div>
                    </div>
                    <div className="text-2xl">🇦🇱</div>
                  </div>
                </CardHeader>
                <CardContent>
                  <p className="text-gray-700 italic">
                    "Hej och Përshëndetje! Mësuesi im thotë që shqip është gjuhë shumë e bukur. Unë jam dakord! 📚✨"
                  </p>
                  <div className="mt-4 flex items-center gap-2 text-sm text-gray-500">
                    <Calendar className="w-4 h-4" />
                    <span>2 javë më parë</span>
                  </div>
                </CardContent>
              </Card>

              {/* Greeting 6 - UK */}
              <Card className="border-2 border-red-200 hover:shadow-xl transition">
                <CardHeader className="pb-3">
                  <div className="flex items-center justify-between mb-2">
                    <div className="flex items-center gap-2">
                      <div className="text-5xl">🇬🇧</div>
                      <div>
                        <div className="font-bold">Drita S.</div>
                        <div className="text-sm text-gray-600">Londër, UK</div>
                      </div>
                    </div>
                    <div className="text-2xl">🇦🇱</div>
                  </div>
                </CardHeader>
                <CardContent>
                  <p className="text-gray-700 italic">
                    "Përshëndetje nga Londra! Kam filluar të mësoj shqip këtë vit dhe tashmë mund të lexoj tregime. Jam e lumtur! 🌟"
                  </p>
                  <div className="mt-4 flex items-center gap-2 text-sm text-gray-500">
                    <Calendar className="w-4 h-4" />
                    <span>3 javë më parë</span>
                  </div>
                </CardContent>
              </Card>
            </div>

            {/* World Map Visual */}
            <Card className="mt-8 bg-gradient-to-br from-blue-50 to-green-50">
              <CardContent className="pt-6">
                <div className="text-center">
                  <div className="text-6xl mb-4">🗺️</div>
                  <h3 className="text-2xl font-bold mb-2">30+ Vende të Përfaqësuara! 🌍</h3>
                  <p className="text-gray-600 mb-4">
                    Shqiptarët e diasporës janë në të gjithë botën dhe të gjithë po mësojnë shqip!
                  </p>
                  <div className="flex flex-wrap justify-center gap-2">
                    {["🇨🇭", "🇩🇪", "🇮🇹", "🇫🇷", "🇬🇧", "🇺🇸", "🇨🇦", "🇦🇺", "🇸🇪", "🇳🇴", "🇬🇷", "🇧🇪", "🇦🇹", "🇳🇱", "🇪🇸", "🇵🇹", "🇩🇰", "🇫🇮", "🇮🇪", "🇵🇱", "🇨🇿", "🇭🇺", "🇷🇴", "🇧🇬", "🇭🇷", "🇷🇸", "🇲🇪", "🇽🇰", "🇲🇰", "🇦🇱"].map(flag => (
                      <span key={flag} className="text-3xl hover:scale-125 transition cursor-pointer">
                        {flag}
                      </span>
                    ))}
                  </div>
                </div>
              </CardContent>
            </Card>
          </TabsContent>

          {/* Resources Tab */}
          <TabsContent value="resources">
            <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
              <Card>
                <CardHeader>
                  <div className="text-4xl mb-2">📚</div>
                  <CardTitle>Libra për Fëmijë</CardTitle>
                  <CardDescription>E-books dhe përralla në shqip</CardDescription>
                </CardHeader>
                <CardContent>
                  <div className="space-y-2 mb-4">
                    <a href="https://www.youtube.com/watch?v=dH3G9bw6Q84" target="_blank" rel="noopener noreferrer" className="block text-sm text-blue-600 hover:underline">📖 Përralla Shqiptare për Fëmijë</a>
                    <a href="https://www.youtube.com/watch?v=vhPjQDZO46Y" target="_blank" rel="noopener noreferrer" className="block text-sm text-blue-600 hover:underline">📖 Tregime Audio për Fëmijë</a>
                    <a href="https://teksteshqip.com" target="_blank" rel="noopener noreferrer" className="block text-sm text-blue-600 hover:underline">📚 Tekste Shqip - Letërsi</a>
                  </div>
                  <Button className="w-full" onClick={() => window.open('https://www.youtube.com/results?search_query=perralla+shqip+per+femije', '_blank')}>
                    <Download className="w-4 h-4 mr-2" />
                    Më Shumë Përralla
                  </Button>
                </CardContent>
              </Card>

              <Card>
                <CardHeader>
                  <div className="text-4xl mb-2">🎵</div>
                  <CardTitle>Këngë për Fëmijë</CardTitle>
                  <CardDescription>Playlist me këngë shqip</CardDescription>
                </CardHeader>
                <CardContent>
                  <div className="space-y-2 mb-4">
                    <a href="https://www.youtube.com/watch?v=ycmkF7WYCBU" target="_blank" rel="noopener noreferrer" className="block text-sm text-blue-600 hover:underline">🎵 Këngë Popullore Shqiptare</a>
                    <a href="https://www.youtube.com/results?search_query=kenge+per+femije+shqip" target="_blank" rel="noopener noreferrer" className="block text-sm text-blue-600 hover:underline">🎵 Këngë Edukative</a>
                    <a href="https://www.youtube.com/results?search_query=valle+popullore+shqiptare" target="_blank" rel="noopener noreferrer" className="block text-sm text-blue-600 hover:underline">💃 Valle Tradicionale</a>
                  </div>
                  <Button className="w-full" onClick={() => window.open('https://www.youtube.com/results?search_query=kenge+per+femije+shqip', '_blank')}>
                    <Play className="w-4 h-4 mr-2" />
                    Dëgjo Tani
                  </Button>
                </CardContent>
              </Card>

              <Card>
                <CardHeader>
                  <div className="text-4xl mb-2">🎨</div>
                  <CardTitle>Fletë Pune</CardTitle>
                  <CardDescription>Aktivitete për printim</CardDescription>
                </CardHeader>
                <CardContent>
                  <div className="space-y-2 mb-4">
                    <p className="text-sm">Aktivitete për mësimin e alfabetit, numrave dhe ngjyrave:</p>
                    <a href="https://www.youtube.com/results?search_query=flete+pune+shqip+alfabeti" target="_blank" rel="noopener noreferrer" className="block text-sm text-blue-600 hover:underline">✏️ Alfabeti Shqip - Fletë Pune</a>
                    <a href="https://www.youtube.com/results?search_query=mesimi+ngjyrat+shqip" target="_blank" rel="noopener noreferrer" className="block text-sm text-blue-600 hover:underline">🎨 Ngjyrat dhe Formattë</a>
                  </div>
                  <Button className="w-full" onClick={() => window.open('https://www.youtube.com/results?search_query=flete+pune+shqip+femije', '_blank')}>
                    <Download className="w-4 h-4 mr-2" />
                    Më Shumë Aktivitete
                  </Button>
                </CardContent>
              </Card>

              <Card>
                <CardHeader>
                  <div className="text-4xl mb-2">🎬</div>
                  <CardTitle>Video Edukative</CardTitle>
                  <CardDescription>Mësime interaktive video</CardDescription>
                </CardHeader>
                <CardContent>
                  <div className="space-y-2 mb-4">
                    <a href="https://www.youtube.com/watch?v=dH3G9bw6Q84" target="_blank" rel="noopener noreferrer" className="block text-sm text-blue-600 hover:underline">📺 Alfabeti i Animuar</a>
                    <a href="https://www.youtube.com/results?search_query=mesim+shqip+per+femije" target="_blank" rel="noopener noreferrer" className="block text-sm text-blue-600 hover:underline">📺 Mësime të Shqipes</a>
                    <a href="https://www.youtube.com/results?search_query=histori+per+femije+shqip" target="_blank" rel="noopener noreferrer" className="block text-sm text-blue-600 hover:underline">📺 Historia për Fëmijë</a>
                  </div>
                  <Button className="w-full" onClick={() => window.open('https://www.youtube.com/results?search_query=video+edukative+shqip+femije', '_blank')}>
                    <Video className="w-4 h-4 mr-2" />
                    Shiko Më Shumë
                  </Button>
                </CardContent>
              </Card>

              <Card>
                <CardHeader>
                  <div className="text-4xl mb-2">🗣️</div>
                  <CardTitle>Fjalorë Audio</CardTitle>
                  <CardDescription>Fjalë me shqiptim</CardDescription>
                </CardHeader>
                <CardContent>
                  <div className="space-y-2 mb-4">
                    <a href="https://www.youtube.com/results?search_query=mesimi+gjuha+shqipe+per+femije" target="_blank" rel="noopener noreferrer" className="block text-sm text-blue-600 hover:underline">🗣️ Fjalë të Përditshme</a>
                    <a href="https://www.youtube.com/results?search_query=shqiptimi+shqip+audio" target="_blank" rel="noopener noreferrer" className="block text-sm text-blue-600 hover:underline">🔊 Shqiptimi i Saktë</a>
                  </div>
                  <Button className="w-full" onClick={() => window.open('https://www.youtube.com/results?search_query=fjalor+shqip+audio', '_blank')}>
                    <Music className="w-4 h-4 mr-2" />
                    Dëgjo Fjalët
                  </Button>
                </CardContent>
              </Card>

              <Card>
                <CardHeader>
                  <div className="text-4xl mb-2">📱</div>
                  <CardTitle>Platforma ALBOT EDU</CardTitle>
                  <CardDescription>Mëso kudo, kurdoherë</CardDescription>
                </CardHeader>
                <CardContent>
                  <p className="text-sm mb-4">Përdorni platformën tonë për mësim interaktiv me kuize dhe lojëra!</p>
                  <Button className="w-full" onClick={() => window.location.href='/'}>
                    <Download className="w-4 h-4 mr-2" />
                    Hyr në Platform
                  </Button>
                </CardContent>
              </Card>
            </div>
          </TabsContent>
        </Tabs>
      </div>

      {/* Content Modal */}
      {showModal && selectedContent && (
        <div 
          className="fixed inset-0 bg-black/80 z-50 flex items-center justify-center p-4"
          onClick={() => setShowModal(false)}
        >
          <div 
            className="bg-white rounded-2xl max-w-5xl w-full max-h-[90vh] overflow-y-auto"
            onClick={(e) => e.stopPropagation()}
          >
            {/* Modal Header */}
            <div className="sticky top-0 bg-gradient-to-r from-red-600 to-black text-white p-6 rounded-t-2xl flex items-center justify-between">
              <div className="flex items-center gap-4">
                <span className="text-6xl">{selectedContent.thumbnail}</span>
                <div>
                  <h2 className="text-2xl font-bold mb-1">{selectedContent.title}</h2>
                  <p className="text-white/80">{selectedContent.description}</p>
                </div>
              </div>
              <button
                onClick={() => setShowModal(false)}
                className="text-white hover:bg-white/10 rounded-full p-2 transition"
              >
                <svg className="w-8 h-8" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                  <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M6 18L18 6M6 6l12 12" />
                </svg>
              </button>
            </div>

            {/* Modal Content */}
            <div className="p-8">
              {/* Video Player */}
              {selectedContent.type === 'video' && selectedContent.videoUrl && (
                <div className="mb-8">
                  <div className="aspect-video bg-gray-900 rounded-xl overflow-hidden">
                    <iframe
                      width="100%"
                      height="100%"
                      src={selectedContent.videoUrl}
                      title={selectedContent.title}
                      frameBorder="0"
                      allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture"
                      allowFullScreen
                      className="w-full h-full"
                    ></iframe>
                  </div>
                </div>
              )}

              {/* Full Content */}
              {selectedContent.fullContent && (
                <div 
                  className="prose prose-lg max-w-none"
                  dangerouslySetInnerHTML={{ __html: selectedContent.fullContent }}
                  style={{
                    fontSize: '16px',
                    lineHeight: '1.8'
                  }}
                />
              )}

              {/* Placeholder for content without fullContent */}
              {!selectedContent.fullContent && !selectedContent.videoUrl && (
                <div className="text-center py-12">
                  <div className="text-6xl mb-4">📚</div>
                  <h3 className="text-2xl font-bold mb-4">Përmbajtja po vjen së shpejti!</h3>
                  <p className="text-gray-600 mb-6">
                    Po punojmë për të shtuar video, audio dhe artikuj të detajuar për këtë temë.
                  </p>
                  <Button onClick={() => setShowModal(false)}>
                    Mbyll
                  </Button>
                </div>
              )}

              {/* Actions */}
              <div className="flex items-center justify-between mt-8 pt-6 border-t">
                <div className="flex gap-3">
                  <Button variant="outline" className="flex items-center gap-2">
                    <Share2 className="w-4 h-4" />
                    Shpërndaje
                  </Button>
                  <Button variant="outline" className="flex items-center gap-2">
                    <Download className="w-4 h-4" />
                    Ruaje
                  </Button>
                </div>
                <Button onClick={() => setShowModal(false)}>
                  Mbyll
                </Button>
              </div>
            </div>
          </div>
        </div>
      )}
    </div>
  );
}
