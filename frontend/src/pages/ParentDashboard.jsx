import { useState, useEffect } from "react";
import { useNavigate } from "react-router-dom";
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from "../components/ui/card";
import { Button } from "../components/ui/button";
import { Tabs, TabsContent, TabsList, TabsTrigger } from "../components/ui/tabs";
import { 
  User, Trophy, TrendingUp, Calendar, BookOpen, 
  CheckCircle, Clock, Star, Award, MessageCircle,
  BarChart3, Target, Brain, Send
} from "lucide-react";
import { toast } from "sonner";

const BACKEND_URL = process.env.REACT_APP_BACKEND_URL || "https://learn-albanian-3.preview.emergentagent.com";

export default function ParentDashboard() {
  const navigate = useNavigate();
  
  // Demo data për prezantim
  const [children] = useState([
    {
      id: "student-1",
      name: "Andi Hoxha",
      grade: 4,
      class: "4A",
      avatar: "👦",
      totalQuizzes: 45,
      completedQuizzes: 38,
      averageScore: 87,
      badges: 12,
      streak: 15
    },
    {
      id: "student-2", 
      name: "Sara Hoxha",
      grade: 6,
      class: "6B",
      avatar: "👧",
      totalQuizzes: 52,
      completedQuizzes: 48,
      averageScore: 92,
      badges: 18,
      streak: 23
    }
  ]);

  const [selectedChild, setSelectedChild] = useState(children[0]);
  
  // Messaging state
  const [showMessageModal, setShowMessageModal] = useState(false);
  const [messageSubject, setMessageSubject] = useState("");
  const [messageContent, setMessageContent] = useState("");
  const [sendingMessage, setSendingMessage] = useState(false);
  
  // Appointment state
  const [showAppointmentModal, setShowAppointmentModal] = useState(false);
  const [appointmentDate, setAppointmentDate] = useState("");
  const [appointmentTime, setAppointmentTime] = useState("10:00-11:00");
  const [appointmentReason, setAppointmentReason] = useState("");
  const [creatingAppointment, setCreatingAppointment] = useState(false);

  const recentActivities = [
    { date: "2024-11-07", subject: "Matematikë", quiz: "Thyesat", score: 95, icon: "🔢" },
    { date: "2024-11-06", subject: "Shkencë", quiz: "Cikli i Ujit", score: 88, icon: "🔬" },
    { date: "2024-11-05", subject: "Shqip", quiz: "Gramatikë", score: 92, icon: "📖" },
    { date: "2024-11-04", subject: "Kulturë", quiz: "Heronjtë", score: 100, icon: "🎭" },
  ];

  const upcomingEvents = [
    { date: "2024-11-10", event: "Provim Matematikë", type: "exam" },
    { date: "2024-11-12", event: "Dita e Prindërve", type: "meeting" },
    { date: "2024-11-15", event: "Konkurs Kulturor", type: "competition" },
  ];

  const subjectProgress = [
    { subject: "Matematikë", progress: 85, icon: "🔢", color: "bg-blue-500" },
    { subject: "Shkencë", progress: 78, icon: "🔬", color: "bg-green-500" },
    { subject: "Gjuha Shqipe", progress: 90, icon: "📖", color: "bg-purple-500" },
    { subject: "Kulturë", progress: 95, icon: "🎭", color: "bg-orange-500" },
  ];

  // Handle sending message to teacher
  const handleSendMessage = async () => {
    if (!messageSubject.trim() || !messageContent.trim()) {
      toast.error("Ju lutem plotësoni të gjitha fushat!");
      return;
    }

    setSendingMessage(true);
    try {
      const response = await fetch(`${BACKEND_URL}/api/school/messages`, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({
          sender_id: "parent-demo-1",
          sender_type: "parent",
          receiver_id: "teacher-demo-1",
          receiver_type: "teacher",
          student_id: selectedChild.id,
          subject: messageSubject,
          message: messageContent
        })
      });

      if (response.ok) {
        toast.success("Mesazhi u dërgua me sukses! 📨");
        setShowMessageModal(false);
        setMessageSubject("");
        setMessageContent("");
      } else {
        toast.error("Gabim në dërgimin e mesazhit");
      }
    } catch (error) {
      console.error("Error sending message:", error);
      toast.error("Gabim në dërgimin e mesazhit");
    }
    setSendingMessage(false);
  };

  // Handle requesting appointment
  const handleRequestAppointment = async () => {
    if (!appointmentDate || !appointmentTime || !appointmentReason.trim()) {
      toast.error("Ju lutem plotësoni të gjitha fushat!");
      return;
    }

    setCreatingAppointment(true);
    try {
      const response = await fetch(`${BACKEND_URL}/api/school/appointments`, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({
          parent_id: "parent-demo-1",
          teacher_id: "teacher-demo-1",
          student_id: selectedChild.id,
          requested_date: new Date(appointmentDate).toISOString(),
          requested_time: appointmentTime,
          reason: appointmentReason
        })
      });

      if (response.ok) {
        toast.success("Kërkesa për takim u dërgua me sukses! 📅");
        setShowAppointmentModal(false);
        setAppointmentDate("");
        setAppointmentTime("10:00-11:00");
        setAppointmentReason("");
      } else {
        toast.error("Gabim në krijimin e takimit");
      }
    } catch (error) {
      console.error("Error creating appointment:", error);
      toast.error("Gabim në krijimin e takimit");
    }
    setCreatingAppointment(false);
  };

  return (
    <div className="min-h-screen bg-gradient-to-br from-blue-50 via-purple-50 to-pink-50">
      {/* Header */}
      <div className="bg-white border-b">
        <div className="container mx-auto px-4 py-6">
          <div className="flex items-center justify-between">
            <div>
              <h1 className="text-3xl font-bold" style={{fontFamily: 'Fredoka'}}>
                Dashboard i Prindit
              </h1>
              <p className="text-gray-600 mt-1">Ndiq përparimin e fëmijëve të tu</p>
            </div>
            <Button onClick={() => navigate("/")}>
              Dalje
            </Button>
          </div>
        </div>
      </div>

      <div className="container mx-auto px-4 py-8">
        {/* Child Selector */}
        <div className="mb-6">
          <label className="block text-sm font-semibold mb-2">Zgjidh Fëmijën:</label>
          <div className="flex gap-3">
            {children.map(child => (
              <Card 
                key={child.id}
                className={`cursor-pointer transition ${selectedChild.id === child.id ? 'ring-2 ring-blue-500' : ''}`}
                onClick={() => setSelectedChild(child)}
              >
                <CardContent className="p-4">
                  <div className="flex items-center gap-3">
                    <div className="text-4xl">{child.avatar}</div>
                    <div>
                      <div className="font-semibold">{child.name}</div>
                      <div className="text-sm text-gray-600">Klasa {child.class}</div>
                    </div>
                  </div>
                </CardContent>
              </Card>
            ))}
          </div>
        </div>

        {/* Stats Overview */}
        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-4 mb-8">
          <Card>
            <CardHeader className="flex flex-row items-center justify-between space-y-0 pb-2">
              <CardTitle className="text-sm font-medium">Kuize të Plotësuara</CardTitle>
              <CheckCircle className="h-4 w-4 text-green-500" />
            </CardHeader>
            <CardContent>
              <div className="text-2xl font-bold">{selectedChild.completedQuizzes}/{selectedChild.totalQuizzes}</div>
              <p className="text-xs text-muted-foreground mt-1">
                {Math.round((selectedChild.completedQuizzes/selectedChild.totalQuizzes)*100)}% kompletuar
              </p>
            </CardContent>
          </Card>

          <Card>
            <CardHeader className="flex flex-row items-center justify-between space-y-0 pb-2">
              <CardTitle className="text-sm font-medium">Rezultat Mesatar</CardTitle>
              <TrendingUp className="h-4 w-4 text-blue-500" />
            </CardHeader>
            <CardContent>
              <div className="text-2xl font-bold">{selectedChild.averageScore}%</div>
              <p className="text-xs text-muted-foreground mt-1">
                +5% nga muaji i kaluar
              </p>
            </CardContent>
          </Card>

          <Card>
            <CardHeader className="flex flex-row items-center justify-between space-y-0 pb-2">
              <CardTitle className="text-sm font-medium">Badges të Fituara</CardTitle>
              <Award className="h-4 w-4 text-yellow-500" />
            </CardHeader>
            <CardContent>
              <div className="text-2xl font-bold">{selectedChild.badges}</div>
              <p className="text-xs text-muted-foreground mt-1">
                3 badge këtë javë
              </p>
            </CardContent>
          </Card>

          <Card>
            <CardHeader className="flex flex-row items-center justify-between space-y-0 pb-2">
              <CardTitle className="text-sm font-medium">Streak Ditore</CardTitle>
              <Star className="h-4 w-4 text-orange-500" />
            </CardHeader>
            <CardContent>
              <div className="text-2xl font-bold">{selectedChild.streak} ditë</div>
              <p className="text-xs text-muted-foreground mt-1">
                Vazhdoni kështu!
              </p>
            </CardContent>
          </Card>
        </div>

        {/* Main Content */}
        <div className="grid grid-cols-1 lg:grid-cols-3 gap-6">
          {/* Left Column */}
          <div className="lg:col-span-2 space-y-6">
            {/* Subject Progress */}
            <Card>
              <CardHeader>
                <CardTitle className="flex items-center gap-2">
                  <BarChart3 className="w-5 h-5" />
                  Përparimi Sipas Lëndës
                </CardTitle>
                <CardDescription>Performanca e {selectedChild.name}</CardDescription>
              </CardHeader>
              <CardContent>
                <div className="space-y-4">
                  {subjectProgress.map((item, idx) => (
                    <div key={idx}>
                      <div className="flex items-center justify-between mb-2">
                        <div className="flex items-center gap-2">
                          <span className="text-2xl">{item.icon}</span>
                          <span className="font-medium">{item.subject}</span>
                        </div>
                        <span className="text-sm font-semibold">{item.progress}%</span>
                      </div>
                      <div className="w-full bg-gray-200 rounded-full h-2">
                        <div 
                          className={`${item.color} h-2 rounded-full transition-all`}
                          style={{ width: `${item.progress}%` }}
                        />
                      </div>
                    </div>
                  ))}
                </div>
              </CardContent>
            </Card>

            {/* Recent Activities */}
            <Card>
              <CardHeader>
                <CardTitle className="flex items-center gap-2">
                  <Clock className="w-5 h-5" />
                  Aktiviteti i Fundit
                </CardTitle>
                <CardDescription>Kuizet e bëra kohët e fundit</CardDescription>
              </CardHeader>
              <CardContent>
                <div className="space-y-3">
                  {recentActivities.map((activity, idx) => (
                    <div key={idx} className="flex items-center justify-between p-3 border rounded-lg hover:bg-gray-50">
                      <div className="flex items-center gap-3">
                        <div className="text-2xl">{activity.icon}</div>
                        <div>
                          <div className="font-medium">{activity.quiz}</div>
                          <div className="text-sm text-gray-600">{activity.subject} • {activity.date}</div>
                        </div>
                      </div>
                      <div className={`font-bold text-lg ${activity.score >= 90 ? 'text-green-600' : activity.score >= 75 ? 'text-blue-600' : 'text-orange-600'}`}>
                        {activity.score}%
                      </div>
                    </div>
                  ))}
                </div>
              </CardContent>
            </Card>

            {/* Learning Recommendations */}
            <Card>
              <CardHeader>
                <CardTitle className="flex items-center gap-2">
                  <Brain className="w-5 h-5" />
                  Rekomandime për Përmirësim
                </CardTitle>
              </CardHeader>
              <CardContent>
                <div className="space-y-3">
                  <div className="p-4 bg-blue-50 border border-blue-200 rounded-lg">
                    <div className="font-semibold text-blue-900 mb-1">Matematikë - Thyesat</div>
                    <p className="text-sm text-blue-700">
                      Rekomandohet të praktikojë më shumë me thyesat e zakonshme. Kuize të reja të disponueshme!
                    </p>
                  </div>
                  <div className="p-4 bg-green-50 border border-green-200 rounded-lg">
                    <div className="font-semibold text-green-900 mb-1">Shkencë - Biologji</div>
                    <p className="text-sm text-green-700">
                      Performancë e shkëlqyer! Vazhdoni me modulin e ri për qelizat.
                    </p>
                  </div>
                </div>
              </CardContent>
            </Card>
          </div>

          {/* Right Column */}
          <div className="space-y-6">
            {/* Upcoming Events */}
            <Card>
              <CardHeader>
                <CardTitle className="flex items-center gap-2">
                  <Calendar className="w-5 h-5" />
                  Ngjarje të Ardhshme
                </CardTitle>
              </CardHeader>
              <CardContent>
                <div className="space-y-3">
                  {upcomingEvents.map((event, idx) => (
                    <div key={idx} className="p-3 border rounded-lg">
                      <div className="flex items-start gap-3">
                        <div className={`w-2 h-2 mt-2 rounded-full ${
                          event.type === 'exam' ? 'bg-red-500' :
                          event.type === 'meeting' ? 'bg-blue-500' :
                          'bg-green-500'
                        }`} />
                        <div className="flex-1">
                          <div className="font-medium">{event.event}</div>
                          <div className="text-sm text-gray-600">{event.date}</div>
                        </div>
                      </div>
                    </div>
                  ))}
                </div>
              </CardContent>
            </Card>

            {/* Communication */}
            <Card>
              <CardHeader>
                <CardTitle className="flex items-center gap-2">
                  <MessageCircle className="w-5 h-5" />
                  Komunikim
                </CardTitle>
              </CardHeader>
              <CardContent>
                <div className="space-y-3">
                  <Button 
                    className="w-full" 
                    variant="outline"
                    onClick={() => setShowMessageModal(true)}
                  >
                    <MessageCircle className="w-4 h-4 mr-2" />
                    Mesazh për Mësuesin
                  </Button>
                  <Button 
                    className="w-full" 
                    variant="outline"
                    onClick={() => setShowAppointmentModal(true)}
                  >
                    <Calendar className="w-4 h-4 mr-2" />
                    Kërko Takim
                  </Button>
                </div>
              </CardContent>
            </Card>

            {/* Achievement Showcase */}
            <Card className="bg-gradient-to-br from-yellow-50 to-orange-50 border-yellow-200">
              <CardHeader>
                <CardTitle className="flex items-center gap-2">
                  <Trophy className="w-5 h-5 text-yellow-600" />
                  Arritje të Fundit
                </CardTitle>
              </CardHeader>
              <CardContent>
                <div className="space-y-3">
                  <div className="flex items-center gap-3 p-3 bg-white rounded-lg">
                    <div className="text-3xl">🏆</div>
                    <div>
                      <div className="font-semibold">Matematikan i Javës</div>
                      <div className="text-xs text-gray-600">100% në 5 kuize</div>
                    </div>
                  </div>
                  <div className="flex items-center gap-3 p-3 bg-white rounded-lg">
                    <div className="text-3xl">⭐</div>
                    <div>
                      <div className="font-semibold">Streak Champion</div>
                      <div className="text-xs text-gray-600">15 ditë radhazi</div>
                    </div>
                  </div>
                  <div className="flex items-center gap-3 p-3 bg-white rounded-lg">
                    <div className="text-3xl">🎯</div>
                    <div>
                      <div className="font-semibold">Perfeksionist</div>
                      <div className="text-xs text-gray-600">3 rezultate 100%</div>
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
