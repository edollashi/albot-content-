import { useState, useEffect } from "react";
import { useNavigate } from "react-router-dom";
import { Card, CardContent, CardHeader, CardTitle } from "../components/ui/card";
import { Button } from "../components/ui/button";
import { 
  Users, Calendar, BookOpen, MessageCircle, CheckCircle, XCircle, 
  Clock, AlertCircle, Plus, Send, LogOut, ChevronDown
} from "lucide-react";
import { toast } from "sonner";

const BACKEND_URL = process.env.REACT_APP_BACKEND_URL || "";

// Demo data for Klasa 2A
const DEMO_STUDENTS = [
  { id: "student-2a-01", name: "Aldi Hoxha", email: "aldi@student.al", parent_name: "Agron Hoxha" },
  { id: "student-2a-02", name: "Besa Kelmendi", email: "besa@student.al", parent_name: "Blerta Kelmendi" },
  { id: "student-2a-03", name: "Drini Berisha", email: "drini@student.al", parent_name: "Dardan Berisha" },
  { id: "student-2a-04", name: "Era Gashi", email: "era@student.al", parent_name: "Enver Gashi" },
  { id: "student-2a-05", name: "Fiona Morina", email: "fiona@student.al", parent_name: "Fatmir Morina" },
  { id: "student-2a-06", name: "Genti Rexhepi", email: "genti@student.al", parent_name: "Gëzim Rexhepi" },
  { id: "student-2a-07", name: "Hana Shala", email: "hana@student.al", parent_name: "Hasan Shala" },
  { id: "student-2a-08", name: "Ilir Krasniqi", email: "ilir@student.al", parent_name: "Ibrahim Krasniqi" },
  { id: "student-2a-09", name: "Jeta Mustafa", email: "jeta@student.al", parent_name: "Jakup Mustafa" },
  { id: "student-2a-10", name: "Klea Ahmeti", email: "klea@student.al", parent_name: "Kujtim Ahmeti" },
  { id: "student-2a-11", name: "Luan Dervishi", email: "luan@student.al", parent_name: "Lulzim Dervishi" },
  { id: "student-2a-12", name: "Mira Bajrami", email: "mira@student.al", parent_name: "Mehmet Bajrami" },
  { id: "student-2a-13", name: "Nora Fazliu", email: "nora@student.al", parent_name: "Naim Fazliu" },
  { id: "student-2a-14", name: "Olti Halili", email: "olti@student.al", parent_name: "Osman Halili" },
  { id: "student-2a-15", name: "Petra Gjoni", email: "petra@student.al", parent_name: "Petrit Gjoni" },
  { id: "student-2a-16", name: "Qendrim Hoti", email: "qendrim@student.al", parent_name: "Qazim Hoti" },
  { id: "student-2a-17", name: "Rina Selmani", email: "rina@student.al", parent_name: "Ramiz Selmani" },
  { id: "student-2a-18", name: "Sara Limani", email: "sara@student.al", parent_name: "Safet Limani" },
  { id: "student-2a-19", name: "Toni Bytyqi", email: "toni@student.al", parent_name: "Taulant Bytyqi" },
  { id: "student-2a-20", name: "Una Gervalla", email: "una@student.al", parent_name: "Ukë Gervalla" },
  { id: "student-2a-21", name: "Vesa Kryeziu", email: "vesa@student.al", parent_name: "Valon Kryeziu" },
  { id: "student-2a-22", name: "Xheni Thaqi", email: "xheni@student.al", parent_name: "Xhelal Thaqi" },
  { id: "student-2a-23", name: "Yll Kuqi", email: "yll@student.al", parent_name: "Ymer Kuqi" },
  { id: "student-2a-24", name: "Zana Duraku", email: "zana@student.al", parent_name: "Zenel Duraku" },
  { id: "student-2a-25", name: "Arta Rugova", email: "arta@student.al", parent_name: "Arben Rugova" },
  { id: "student-2a-26", name: "Blerim Veseli", email: "blerim@student.al", parent_name: "Bujar Veseli" },
];

const DEMO_MESSAGES = [
  { id: 1, from: "Agron Hoxha", student: "Aldi Hoxha", message: "Përshëndetje! Aldi nuk do të vijë nesër sepse ka vizitë mjekësore.", date: "2024-12-16", read: false },
  { id: 2, from: "Blerta Kelmendi", student: "Besa Kelmendi", message: "A mund të më tregoni si po shkon Besa në matematikë?", date: "2024-12-15", read: false },
  { id: 3, from: "Dardan Berisha", student: "Drini Berisha", message: "Faleminderit për punën e mirë me Drinin!", date: "2024-12-14", read: true },
  { id: 4, from: "Enver Gashi", student: "Era Gashi", message: "Era ka harruar librin në shtëpi, do ta sjellë nesër.", date: "2024-12-13", read: true },
];

const SUBJECTS = [
  { id: "math", name: "Matematikë" },
  { id: "albanian", name: "Gjuhë Shqipe" },
  { id: "english", name: "Anglisht" },
  { id: "science", name: "Shkencë" },
  { id: "history", name: "Histori" },
  { id: "art", name: "Art" },
];

export default function TeacherFullDashboard() {
  const navigate = useNavigate();
  const [activeTab, setActiveTab] = useState('students');
  const [students, setStudents] = useState(DEMO_STUDENTS);
  const [messages, setMessages] = useState(DEMO_MESSAGES);
  
  // Attendance state
  const [selectedDate, setSelectedDate] = useState(new Date().toISOString().split('T')[0]);
  const [attendanceData, setAttendanceData] = useState({});
  
  // Grades state
  const [selectedSubject, setSelectedSubject] = useState('math');
  const [gradesData, setGradesData] = useState({});
  const [showGradeModal, setShowGradeModal] = useState(false);
  const [selectedStudent, setSelectedStudent] = useState(null);
  const [newGrade, setNewGrade] = useState({ value: 5, type: 'quiz', description: '' });
  
  // Message reply state
  const [replyMessage, setReplyMessage] = useState('');
  const [replyingTo, setReplyingTo] = useState(null);

  const teacher = {
    name: "Teuta Molla",
    class: "Klasa 2A",
    school: "Shkolla Fillore 'Skënderbeu'"
  };

  const markAttendance = (studentId, status) => {
    setAttendanceData(prev => ({ ...prev, [studentId]: status }));
    const statusText = {
      present: 'Prezent',
      absent: 'Mungon',
      late: 'Vonë',
      excused: 'Arsyetuar'
    }[status];
    toast.success(`✓ ${students.find(s => s.id === studentId)?.name}: ${statusText}`);
  };

  const addGrade = () => {
    if (!selectedStudent) return;
    
    const gradeEntry = {
      id: Date.now(),
      value: newGrade.value,
      type: newGrade.type,
      description: newGrade.description,
      date: new Date().toISOString().split('T')[0],
      subject: selectedSubject
    };
    
    setGradesData(prev => ({
      ...prev,
      [selectedStudent.id]: [...(prev[selectedStudent.id] || []), gradeEntry]
    }));
    
    toast.success(`✓ Nota ${newGrade.value} u shtua për ${selectedStudent.name}`);
    setShowGradeModal(false);
    setSelectedStudent(null);
    setNewGrade({ value: 5, type: 'quiz', description: '' });
  };

  const getStudentAverage = (studentId) => {
    const grades = gradesData[studentId] || [];
    if (grades.length === 0) return '-';
    const sum = grades.reduce((acc, g) => acc + g.value, 0);
    return (sum / grades.length).toFixed(1);
  };

  const sendReply = (messageId) => {
    if (!replyMessage.trim()) return;
    toast.success('✓ Mesazhi u dërgua!');
    setReplyMessage('');
    setReplyingTo(null);
    // Mark as read
    setMessages(prev => prev.map(m => m.id === messageId ? { ...m, read: true } : m));
  };

  const unreadCount = messages.filter(m => !m.read).length;

  const handleLogout = () => {
    localStorage.clear();
    navigate('/');
    toast.success("U shkëputët me sukses");
  };

  return (
    <div className="min-h-screen bg-gradient-to-br from-blue-50 via-indigo-50 to-purple-50">
      {/* Header */}
      <div className="bg-white shadow-md sticky top-0 z-20">
        <div className="max-w-7xl mx-auto px-4 py-4">
          <div className="flex items-center justify-between">
            <div>
              <h1 className="text-2xl font-bold text-gray-900">
                👩‍🏫 Paneli i Mësuesit
              </h1>
              <p className="text-gray-600 text-sm">
                {teacher.name} • {teacher.class} • {teacher.school}
              </p>
            </div>
            <Button onClick={handleLogout} variant="outline" className="flex items-center gap-2">
              <LogOut className="w-4 h-4" />
              Dil
            </Button>
          </div>
        </div>
      </div>

      {/* Stats */}
      <div className="max-w-7xl mx-auto px-4 py-6">
        <div className="grid grid-cols-2 md:grid-cols-4 gap-4 mb-6">
          <Card className="bg-gradient-to-br from-blue-500 to-blue-600 text-white">
            <CardContent className="p-4">
              <Users className="w-8 h-8 mb-2 opacity-80" />
              <div className="text-3xl font-bold">{students.length}</div>
              <div className="text-sm opacity-90">Nxënës</div>
            </CardContent>
          </Card>
          <Card className="bg-gradient-to-br from-green-500 to-green-600 text-white">
            <CardContent className="p-4">
              <CheckCircle className="w-8 h-8 mb-2 opacity-80" />
              <div className="text-3xl font-bold">
                {Object.values(attendanceData).filter(v => v === 'present').length}
              </div>
              <div className="text-sm opacity-90">Prezent Sot</div>
            </CardContent>
          </Card>
          <Card className="bg-gradient-to-br from-orange-500 to-orange-600 text-white">
            <CardContent className="p-4">
              <XCircle className="w-8 h-8 mb-2 opacity-80" />
              <div className="text-3xl font-bold">
                {Object.values(attendanceData).filter(v => v === 'absent').length}
              </div>
              <div className="text-sm opacity-90">Mungojnë</div>
            </CardContent>
          </Card>
          <Card className="bg-gradient-to-br from-purple-500 to-purple-600 text-white">
            <CardContent className="p-4">
              <MessageCircle className="w-8 h-8 mb-2 opacity-80" />
              <div className="text-3xl font-bold">{unreadCount}</div>
              <div className="text-sm opacity-90">Mesazhe të Reja</div>
            </CardContent>
          </Card>
        </div>

        {/* Tabs */}
        <div className="bg-white rounded-xl shadow-md mb-6">
          <div className="flex border-b">
            {[
              { id: 'students', label: 'Lista e Nxënësve', icon: Users },
              { id: 'attendance', label: 'Mungesat', icon: Calendar },
              { id: 'grades', label: 'Notat', icon: BookOpen },
              { id: 'messages', label: `Mesazhet ${unreadCount > 0 ? `(${unreadCount})` : ''}`, icon: MessageCircle },
            ].map(tab => (
              <button
                key={tab.id}
                onClick={() => setActiveTab(tab.id)}
                className={`flex-1 py-4 px-4 font-medium flex items-center justify-center gap-2 transition-colors ${
                  activeTab === tab.id 
                    ? 'text-blue-600 border-b-2 border-blue-600 bg-blue-50' 
                    : 'text-gray-500 hover:text-gray-700 hover:bg-gray-50'
                }`}
              >
                <tab.icon className="w-5 h-5" />
                <span className="hidden sm:inline">{tab.label}</span>
              </button>
            ))}
          </div>

          <div className="p-6">
            {/* Students Tab */}
            {activeTab === 'students' && (
              <div>
                <h2 className="text-xl font-bold mb-4">📚 Lista e Nxënësve - {teacher.class}</h2>
                <div className="overflow-x-auto">
                  <table className="w-full">
                    <thead>
                      <tr className="bg-gray-50 border-b">
                        <th className="text-left py-3 px-4 font-semibold">#</th>
                        <th className="text-left py-3 px-4 font-semibold">Emri i Nxënësit</th>
                        <th className="text-left py-3 px-4 font-semibold">Email</th>
                        <th className="text-left py-3 px-4 font-semibold">Prindi</th>
                        <th className="text-left py-3 px-4 font-semibold">Nota Mesatare</th>
                      </tr>
                    </thead>
                    <tbody>
                      {students.map((student, index) => (
                        <tr key={student.id} className="border-b hover:bg-gray-50">
                          <td className="py-3 px-4 text-gray-500">{index + 1}</td>
                          <td className="py-3 px-4 font-medium">{student.name}</td>
                          <td className="py-3 px-4 text-blue-600">{student.email}</td>
                          <td className="py-3 px-4 text-gray-600">{student.parent_name}</td>
                          <td className="py-3 px-4">
                            <span className={`px-3 py-1 rounded-full text-sm font-semibold ${
                              getStudentAverage(student.id) !== '-' 
                                ? parseFloat(getStudentAverage(student.id)) >= 4 
                                  ? 'bg-green-100 text-green-700'
                                  : parseFloat(getStudentAverage(student.id)) >= 3
                                    ? 'bg-yellow-100 text-yellow-700'
                                    : 'bg-red-100 text-red-700'
                                : 'bg-gray-100 text-gray-500'
                            }`}>
                              {getStudentAverage(student.id)}
                            </span>
                          </td>
                        </tr>
                      ))}
                    </tbody>
                  </table>
                </div>
              </div>
            )}

            {/* Attendance Tab */}
            {activeTab === 'attendance' && (
              <div>
                <div className="flex items-center justify-between mb-4">
                  <h2 className="text-xl font-bold">📅 Regjistri i Mungesave</h2>
                  <input
                    type="date"
                    value={selectedDate}
                    onChange={(e) => setSelectedDate(e.target.value)}
                    className="border rounded-lg px-4 py-2"
                  />
                </div>
                <div className="overflow-x-auto">
                  <table className="w-full">
                    <thead>
                      <tr className="bg-gray-50 border-b">
                        <th className="text-left py-3 px-4 font-semibold">#</th>
                        <th className="text-left py-3 px-4 font-semibold">Nxënësi</th>
                        <th className="text-center py-3 px-4 font-semibold">Statusi</th>
                        <th className="text-center py-3 px-4 font-semibold">Veprime</th>
                      </tr>
                    </thead>
                    <tbody>
                      {students.map((student, index) => (
                        <tr key={student.id} className="border-b hover:bg-gray-50">
                          <td className="py-3 px-4 text-gray-500">{index + 1}</td>
                          <td className="py-3 px-4 font-medium">{student.name}</td>
                          <td className="py-3 px-4 text-center">
                            {attendanceData[student.id] ? (
                              <span className={`px-3 py-1 rounded-full text-sm font-semibold ${
                                attendanceData[student.id] === 'present' ? 'bg-green-100 text-green-700' :
                                attendanceData[student.id] === 'absent' ? 'bg-red-100 text-red-700' :
                                attendanceData[student.id] === 'late' ? 'bg-yellow-100 text-yellow-700' :
                                'bg-blue-100 text-blue-700'
                              }`}>
                                {attendanceData[student.id] === 'present' ? '✓ Prezent' :
                                 attendanceData[student.id] === 'absent' ? '✗ Mungon' :
                                 attendanceData[student.id] === 'late' ? '⏰ Vonë' : '📝 Arsyetuar'}
                              </span>
                            ) : (
                              <span className="text-gray-400">Pa shënuar</span>
                            )}
                          </td>
                          <td className="py-3 px-4">
                            <div className="flex justify-center gap-1">
                              <button
                                onClick={() => markAttendance(student.id, 'present')}
                                className={`p-2 rounded-lg transition-colors ${
                                  attendanceData[student.id] === 'present' 
                                    ? 'bg-green-500 text-white' 
                                    : 'bg-green-100 text-green-600 hover:bg-green-200'
                                }`}
                                title="Prezent"
                              >
                                <CheckCircle className="w-5 h-5" />
                              </button>
                              <button
                                onClick={() => markAttendance(student.id, 'absent')}
                                className={`p-2 rounded-lg transition-colors ${
                                  attendanceData[student.id] === 'absent' 
                                    ? 'bg-red-500 text-white' 
                                    : 'bg-red-100 text-red-600 hover:bg-red-200'
                                }`}
                                title="Mungon"
                              >
                                <XCircle className="w-5 h-5" />
                              </button>
                              <button
                                onClick={() => markAttendance(student.id, 'late')}
                                className={`p-2 rounded-lg transition-colors ${
                                  attendanceData[student.id] === 'late' 
                                    ? 'bg-yellow-500 text-white' 
                                    : 'bg-yellow-100 text-yellow-600 hover:bg-yellow-200'
                                }`}
                                title="Vonë"
                              >
                                <Clock className="w-5 h-5" />
                              </button>
                              <button
                                onClick={() => markAttendance(student.id, 'excused')}
                                className={`p-2 rounded-lg transition-colors ${
                                  attendanceData[student.id] === 'excused' 
                                    ? 'bg-blue-500 text-white' 
                                    : 'bg-blue-100 text-blue-600 hover:bg-blue-200'
                                }`}
                                title="Arsyetuar"
                              >
                                <AlertCircle className="w-5 h-5" />
                              </button>
                            </div>
                          </td>
                        </tr>
                      ))}
                    </tbody>
                  </table>
                </div>
              </div>
            )}

            {/* Grades Tab */}
            {activeTab === 'grades' && (
              <div>
                <div className="flex items-center justify-between mb-4">
                  <h2 className="text-xl font-bold">📝 Notat e Nxënësve</h2>
                  <select
                    value={selectedSubject}
                    onChange={(e) => setSelectedSubject(e.target.value)}
                    className="border rounded-lg px-4 py-2"
                  >
                    {SUBJECTS.map(subject => (
                      <option key={subject.id} value={subject.id}>{subject.name}</option>
                    ))}
                  </select>
                </div>
                <div className="overflow-x-auto">
                  <table className="w-full">
                    <thead>
                      <tr className="bg-gray-50 border-b">
                        <th className="text-left py-3 px-4 font-semibold">#</th>
                        <th className="text-left py-3 px-4 font-semibold">Nxënësi</th>
                        <th className="text-left py-3 px-4 font-semibold">Notat</th>
                        <th className="text-center py-3 px-4 font-semibold">Mesatarja</th>
                        <th className="text-center py-3 px-4 font-semibold">Shto Notë</th>
                      </tr>
                    </thead>
                    <tbody>
                      {students.map((student, index) => (
                        <tr key={student.id} className="border-b hover:bg-gray-50">
                          <td className="py-3 px-4 text-gray-500">{index + 1}</td>
                          <td className="py-3 px-4 font-medium">{student.name}</td>
                          <td className="py-3 px-4">
                            <div className="flex flex-wrap gap-1">
                              {(gradesData[student.id] || [])
                                .filter(g => g.subject === selectedSubject)
                                .map(grade => (
                                  <span 
                                    key={grade.id}
                                    className={`px-2 py-1 rounded text-sm font-semibold ${
                                      grade.value >= 4 ? 'bg-green-100 text-green-700' :
                                      grade.value >= 3 ? 'bg-yellow-100 text-yellow-700' :
                                      'bg-red-100 text-red-700'
                                    }`}
                                    title={grade.description || grade.type}
                                  >
                                    {grade.value}
                                  </span>
                                ))}
                              {(!gradesData[student.id] || gradesData[student.id].filter(g => g.subject === selectedSubject).length === 0) && (
                                <span className="text-gray-400 text-sm">Nuk ka nota</span>
                              )}
                            </div>
                          </td>
                          <td className="py-3 px-4 text-center">
                            <span className={`px-3 py-1 rounded-full text-sm font-bold ${
                              getStudentAverage(student.id) !== '-'
                                ? parseFloat(getStudentAverage(student.id)) >= 4
                                  ? 'bg-green-100 text-green-700'
                                  : 'bg-yellow-100 text-yellow-700'
                                : 'bg-gray-100 text-gray-500'
                            }`}>
                              {getStudentAverage(student.id)}
                            </span>
                          </td>
                          <td className="py-3 px-4 text-center">
                            <Button
                              size="sm"
                              onClick={() => {
                                setSelectedStudent(student);
                                setShowGradeModal(true);
                              }}
                              className="bg-blue-500 hover:bg-blue-600"
                            >
                              <Plus className="w-4 h-4 mr-1" />
                              Shto
                            </Button>
                          </td>
                        </tr>
                      ))}
                    </tbody>
                  </table>
                </div>
              </div>
            )}

            {/* Messages Tab */}
            {activeTab === 'messages' && (
              <div>
                <h2 className="text-xl font-bold mb-4">💬 Mesazhet nga Prindërit</h2>
                <div className="space-y-4">
                  {messages.map(msg => (
                    <Card key={msg.id} className={`${!msg.read ? 'border-l-4 border-l-blue-500 bg-blue-50' : ''}`}>
                      <CardContent className="p-4">
                        <div className="flex justify-between items-start mb-2">
                          <div>
                            <span className="font-semibold">{msg.from}</span>
                            <span className="text-gray-500 text-sm ml-2">(Prindi i {msg.student})</span>
                          </div>
                          <span className="text-gray-400 text-sm">{msg.date}</span>
                        </div>
                        <p className="text-gray-700 mb-3">{msg.message}</p>
                        
                        {replyingTo === msg.id ? (
                          <div className="mt-3 flex gap-2">
                            <input
                              type="text"
                              value={replyMessage}
                              onChange={(e) => setReplyMessage(e.target.value)}
                              placeholder="Shkruaj përgjigjen..."
                              className="flex-1 border rounded-lg px-3 py-2"
                            />
                            <Button onClick={() => sendReply(msg.id)} className="bg-green-500 hover:bg-green-600">
                              <Send className="w-4 h-4 mr-1" />
                              Dërgo
                            </Button>
                            <Button variant="outline" onClick={() => setReplyingTo(null)}>
                              Anulo
                            </Button>
                          </div>
                        ) : (
                          <Button 
                            variant="outline" 
                            size="sm"
                            onClick={() => setReplyingTo(msg.id)}
                          >
                            <MessageCircle className="w-4 h-4 mr-1" />
                            Përgjigju
                          </Button>
                        )}
                      </CardContent>
                    </Card>
                  ))}
                </div>
              </div>
            )}
          </div>
        </div>
      </div>

      {/* Grade Modal */}
      {showGradeModal && selectedStudent && (
        <div className="fixed inset-0 bg-black/50 flex items-center justify-center z-50">
          <Card className="w-full max-w-md mx-4">
            <CardHeader>
              <CardTitle>Shto Notë për {selectedStudent.name}</CardTitle>
            </CardHeader>
            <CardContent className="space-y-4">
              <div>
                <label className="block text-sm font-medium mb-1">Nota (1-5)</label>
                <select
                  value={newGrade.value}
                  onChange={(e) => setNewGrade(prev => ({ ...prev, value: parseInt(e.target.value) }))}
                  className="w-full border rounded-lg px-3 py-2"
                >
                  {[5, 4, 3, 2, 1].map(n => (
                    <option key={n} value={n}>{n}</option>
                  ))}
                </select>
              </div>
              <div>
                <label className="block text-sm font-medium mb-1">Lloji</label>
                <select
                  value={newGrade.type}
                  onChange={(e) => setNewGrade(prev => ({ ...prev, type: e.target.value }))}
                  className="w-full border rounded-lg px-3 py-2"
                >
                  <option value="quiz">Kuiz</option>
                  <option value="test">Test</option>
                  <option value="homework">Detyrë Shtëpie</option>
                  <option value="oral">Pyetje Gojore</option>
                  <option value="project">Projekt</option>
                </select>
              </div>
              <div>
                <label className="block text-sm font-medium mb-1">Përshkrimi (opsional)</label>
                <input
                  type="text"
                  value={newGrade.description}
                  onChange={(e) => setNewGrade(prev => ({ ...prev, description: e.target.value }))}
                  placeholder="p.sh. Kapitulli 5"
                  className="w-full border rounded-lg px-3 py-2"
                />
              </div>
              <div className="flex gap-2 pt-2">
                <Button onClick={addGrade} className="flex-1 bg-green-500 hover:bg-green-600">
                  ✓ Ruaj Notën
                </Button>
                <Button 
                  variant="outline" 
                  onClick={() => {
                    setShowGradeModal(false);
                    setSelectedStudent(null);
                  }}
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
