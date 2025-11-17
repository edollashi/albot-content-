import { useState, useEffect } from "react";
import { useNavigate } from "react-router-dom";
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from "../components/ui/card";
import { Button } from "../components/ui/button";
import { Tabs, TabsContent, TabsList, TabsTrigger } from "../components/ui/tabs";
import { 
  User, Trophy, TrendingUp, Calendar, BookOpen, 
  CheckCircle, Clock, Star, Award, MessageCircle,
  BarChart3, Target, Brain, Send, XCircle, AlertCircle
} from "lucide-react";
import { toast } from "sonner";
import AttendanceLineChart from "../components/charts/AttendanceLineChart";
import PerformanceLineChart from "../components/charts/PerformanceLineChart";
import GradeBarChart from "../components/charts/GradeBarChart";

const BACKEND_URL = process.env.REACT_APP_BACKEND_URL || "https://learning-platform-23.preview.emergentagent.com";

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
      streak: 15,
      absences: 2,
      totalDays: 30,
      absenceDates: ["4 Nëntor", "15 Tetor"]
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
      streak: 23,
      absences: 0,
      totalDays: 30,
      absenceDates: []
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

  // Chart data for visual reports
  const [studentAttendanceData] = useState([
    { date: "1 Nën", attendance: 100 },
    { date: "2 Nën", attendance: 100 },
    { date: "3 Nën", attendance: 100 },
    { date: "4 Nën", attendance: 0 },
    { date: "5 Nën", attendance: 100 },
    { date: "6 Nën", attendance: 100 },
    { date: "7 Nën", attendance: 100 },
  ]);

  const [studentPerformanceData] = useState([
    { date: "1 Nën", score: 85 },
    { date: "2 Nën", score: 88 },
    { date: "3 Nën", score: 92 },
    { date: "4 Nën", score: 87 },
    { date: "5 Nën", score: 95 },
    { date: "6 Nën", score: 90 },
    { date: "7 Nën", score: 93 },
  ]);

  const [studentGradesData] = useState([
    { subject: "Matematikë", grade: 4.5 },
    { subject: "Shqip", grade: 4.8 },
    { subject: "Shkencë", grade: 4.2 },
    { subject: "Anglisht", grade: 4.3 },
    { subject: "Histori", grade: 4.6 },
  ]);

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
          receiver_id: "demo-teacher-1",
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
        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-5 gap-4 mb-8">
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

          <Card className={selectedChild.absences > 0 ? "border-red-200 bg-red-50" : "border-green-200 bg-green-50"}>
            <CardHeader className="flex flex-row items-center justify-between space-y-0 pb-2">
              <CardTitle className="text-sm font-medium">Mungesa</CardTitle>
              {selectedChild.absences > 0 ? (
                <XCircle className="h-4 w-4 text-red-500" />
              ) : (
                <CheckCircle className="h-4 w-4 text-green-500" />
              )}
            </CardHeader>
            <CardContent>
              <div className={`text-2xl font-bold ${selectedChild.absences > 0 ? 'text-red-600' : 'text-green-600'}`}>
                {selectedChild.absences}/{selectedChild.totalDays}
              </div>
              <p className="text-xs text-muted-foreground mt-1">
                {selectedChild.absences === 0 ? '100% prania!' : `${Math.round((1 - selectedChild.absences/selectedChild.totalDays) * 100)}% prania`}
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

            {/* Visual Reports - Charts */}
            <Card>
              <CardHeader>
                <CardTitle className="flex items-center gap-2">
                  <TrendingUp className="w-5 h-5 text-green-500" />
                  Përparimi në Kuize
                </CardTitle>
                <CardDescription>Rezultatet e {selectedChild.name} gjatë javës</CardDescription>
              </CardHeader>
              <CardContent>
                <PerformanceLineChart data={studentPerformanceData} title="" />
              </CardContent>
            </Card>

            <Card>
              <CardHeader>
                <CardTitle className="flex items-center gap-2">
                  <Calendar className="w-5 h-5 text-blue-500" />
                  Prania në Shkollë
                </CardTitle>
                <CardDescription>Prania e {selectedChild.name} javën e fundit</CardDescription>
              </CardHeader>
              <CardContent>
                <AttendanceLineChart data={studentAttendanceData} title="" />
              </CardContent>
            </Card>

            <Card>
              <CardHeader>
                <CardTitle className="flex items-center gap-2">
                  <Award className="w-5 h-5 text-purple-500" />
                  Notat sipas Lëndës
                </CardTitle>
                <CardDescription>Notat mesatare të {selectedChild.name}</CardDescription>
              </CardHeader>
              <CardContent>
                <GradeBarChart data={studentGradesData} title="" />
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

            {/* Attendance Details */}
            <Card className={selectedChild.absences > 0 ? "border-red-200" : "border-green-200"}>
              <CardHeader>
                <CardTitle className="flex items-center gap-2">
                  {selectedChild.absences > 0 ? (
                    <AlertCircle className="w-5 h-5 text-red-500" />
                  ) : (
                    <CheckCircle className="w-5 h-5 text-green-500" />
                  )}
                  Detajet e Pranisë
                </CardTitle>
                <CardDescription>
                  Prania e {selectedChild.name} në shkollë
                </CardDescription>
              </CardHeader>
              <CardContent>
                <div className="space-y-4">
                  <div className="flex items-center justify-between p-3 bg-gray-50 rounded-lg">
                    <div>
                      <div className="text-sm text-gray-600">Totali i Ditëve</div>
                      <div className="text-2xl font-bold">{selectedChild.totalDays}</div>
                    </div>
                    <div>
                      <div className="text-sm text-gray-600">Mungesa</div>
                      <div className={`text-2xl font-bold ${selectedChild.absences > 0 ? 'text-red-600' : 'text-green-600'}`}>
                        {selectedChild.absences}
                      </div>
                    </div>
                    <div>
                      <div className="text-sm text-gray-600">Prania</div>
                      <div className="text-2xl font-bold text-blue-600">
                        {Math.round((1 - selectedChild.absences/selectedChild.totalDays) * 100)}%
                      </div>
                    </div>
                  </div>

                  {selectedChild.absences > 0 ? (
                    <div className="p-3 bg-red-50 border border-red-200 rounded-lg">
                      <div className="font-semibold text-red-900 mb-2 flex items-center gap-2">
                        <XCircle className="w-4 h-4" />
                        Ditët e Munguara:
                      </div>
                      <div className="space-y-1">
                        {selectedChild.absenceDates.map((date, idx) => (
                          <div key={idx} className="text-sm text-red-700 flex items-center gap-2">
                            <div className="w-1.5 h-1.5 bg-red-500 rounded-full" />
                            {date}
                          </div>
                        ))}
                      </div>
                    </div>
                  ) : (
                    <div className="p-3 bg-green-50 border border-green-200 rounded-lg">
                      <div className="font-semibold text-green-900 mb-1 flex items-center gap-2">
                        <CheckCircle className="w-4 h-4" />
                        Prania e Përsosur!
                      </div>
                      <div className="text-sm text-green-700">
                        {selectedChild.name} nuk ka asnjë mungesë këtë muaj. Vazhdo kështu! 🎉
                      </div>
                    </div>
                  )}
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

      {/* Message Modal */}
      {showMessageModal && (
        <div className="fixed inset-0 bg-black/50 flex items-center justify-center z-50 p-4">
          <Card className="w-full max-w-2xl">
            <CardHeader>
              <CardTitle>Dërgo Mesazh për Mësuesin 📨</CardTitle>
              <CardDescription>Për nxënësin: {selectedChild.name}</CardDescription>
            </CardHeader>
            <CardContent className="space-y-4">
              <div>
                <label className="block text-sm font-semibold mb-2">Subjekti</label>
                <input
                  type="text"
                  placeholder="p.sh. Pyetje rreth detyrës së matematikës"
                  value={messageSubject}
                  onChange={(e) => setMessageSubject(e.target.value)}
                  className="w-full px-4 py-2 border-2 border-gray-200 rounded-lg focus:border-blue-500 focus:outline-none"
                />
              </div>
              <div>
                <label className="block text-sm font-semibold mb-2">Mesazhi</label>
                <textarea
                  placeholder="Shkruaj mesazhin tuaj këtu..."
                  value={messageContent}
                  onChange={(e) => setMessageContent(e.target.value)}
                  rows="6"
                  className="w-full px-4 py-2 border-2 border-gray-200 rounded-lg focus:border-blue-500 focus:outline-none"
                />
              </div>
              <div className="flex gap-3 pt-4">
                <Button 
                  onClick={handleSendMessage}
                  disabled={sendingMessage}
                  className="flex-1 bg-blue-600 hover:bg-blue-700"
                >
                  <Send className="w-4 h-4 mr-2" />
                  {sendingMessage ? "Duke dërguar..." : "Dërgo Mesazh"}
                </Button>
                <Button 
                  onClick={() => setShowMessageModal(false)}
                  variant="outline"
                  className="flex-1"
                >
                  Anulo
                </Button>
              </div>
            </CardContent>
          </Card>
        </div>
      )}

      {/* Appointment Modal */}
      {showAppointmentModal && (
        <div className="fixed inset-0 bg-black/50 flex items-center justify-center z-50 p-4">
          <Card className="w-full max-w-2xl">
            <CardHeader>
              <CardTitle>Kërko Takim me Mësuesin 📅</CardTitle>
              <CardDescription>Për nxënësin: {selectedChild.name}</CardDescription>
            </CardHeader>
            <CardContent className="space-y-4">
              <div className="grid grid-cols-2 gap-4">
                <div>
                  <label className="block text-sm font-semibold mb-2">Data e Preferuar</label>
                  <input
                    type="date"
                    value={appointmentDate}
                    onChange={(e) => setAppointmentDate(e.target.value)}
                    min={new Date().toISOString().split('T')[0]}
                    className="w-full px-4 py-2 border-2 border-gray-200 rounded-lg focus:border-blue-500 focus:outline-none"
                  />
                </div>
                <div>
                  <label className="block text-sm font-semibold mb-2">Orari i Preferuar</label>
                  <select
                    value={appointmentTime}
                    onChange={(e) => setAppointmentTime(e.target.value)}
                    className="w-full px-4 py-2 border-2 border-gray-200 rounded-lg focus:border-blue-500 focus:outline-none"
                  >
                    <option value="08:00-09:00">08:00 - 09:00</option>
                    <option value="09:00-10:00">09:00 - 10:00</option>
                    <option value="10:00-11:00">10:00 - 11:00</option>
                    <option value="11:00-12:00">11:00 - 12:00</option>
                    <option value="14:00-15:00">14:00 - 15:00</option>
                    <option value="15:00-16:00">15:00 - 16:00</option>
                    <option value="16:00-17:00">16:00 - 17:00</option>
                  </select>
                </div>
              </div>
              <div>
                <label className="block text-sm font-semibold mb-2">Arsyeja e Takimit</label>
                <textarea
                  placeholder="Shpjego çfarë dëshiron të diskutosh..."
                  value={appointmentReason}
                  onChange={(e) => setAppointmentReason(e.target.value)}
                  rows="4"
                  className="w-full px-4 py-2 border-2 border-gray-200 rounded-lg focus:border-blue-500 focus:outline-none"
                />
              </div>
              <div className="flex gap-3 pt-4">
                <Button 
                  onClick={handleRequestAppointment}
                  disabled={creatingAppointment}
                  className="flex-1 bg-green-600 hover:bg-green-700"
                >
                  <Calendar className="w-4 h-4 mr-2" />
                  {creatingAppointment ? "Duke krijuar..." : "Kërko Takim"}
                </Button>
                <Button 
                  onClick={() => setShowAppointmentModal(false)}
                  variant="outline"
                  className="flex-1"
                >
                  Anulo
                </Button>
              </div>
            </CardContent>
          </Card>
        </div>
      )}
    </div>
  );
}
