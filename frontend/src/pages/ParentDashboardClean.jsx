import { useState, useEffect } from "react";
import { useSearchParams, useNavigate } from "react-router-dom";
import { Card, CardContent } from "../components/ui/card";
import { Button } from "../components/ui/button";
import { ArrowLeft, LogOut, Calendar, BookOpen, MessageCircle } from "lucide-react";
import { toast } from "sonner";

const BACKEND_URL = process.env.REACT_APP_BACKEND_URL || "";

export default function ParentDashboardClean() {
  const [searchParams] = useSearchParams();
  const navigate = useNavigate();
  const parentId = searchParams.get('parentId');
  
  const [parent, setParent] = useState(null);
  const [children, setChildren] = useState([]);
  const [selectedChild, setSelectedChild] = useState(null);
  const [activeTab, setActiveTab] = useState('attendance');
  const [loading, setLoading] = useState(true);
  
  // Data
  const [attendanceData, setAttendanceData] = useState([]);
  const [gradesData, setGradesData] = useState([]);
  
  // Message modal state
  const [showMessageModal, setShowMessageModal] = useState(false);
  const [messageSubject, setMessageSubject] = useState("");
  const [messageContent, setMessageContent] = useState("");
  const [sendingMessage, setSendingMessage] = useState(false);

  const subjects = {
    math: "Matematikë",
    albanian: "Gjuhë Shqipe",
    science: "Shkencë",
    english: "Anglisht",
    art: "Art",
    music: "Muzikë",
    pe: "Edukim Fizik"
  };

  useEffect(() => {
    loadParentData();
  }, [parentId]);

  useEffect(() => {
    if (selectedChild) {
      if (activeTab === 'attendance') {
        loadAttendance();
      } else {
        loadGrades();
      }
    }
  }, [selectedChild, activeTab]);

  const loadParentData = async () => {
    try {
      // Try to load parent info from attendance-grades API
      let parentData = null;
      const parentRes = await fetch(`${BACKEND_URL}/api/attendance-grades/users/${parentId}`);
      if (parentRes.ok) {
        parentData = await parentRes.json();
      } else {
        // Fallback to demo parents API
        const demoRes = await fetch(`${BACKEND_URL}/api/parents/${parentId}`);
        if (demoRes.ok) {
          parentData = await demoRes.json();
          // Set demo child info
          if (parentData.child_id) {
            parentData.children_ids = [parentData.child_id];
          }
        }
      }
      
      if (parentData) {
        setParent(parentData);
        
        // Load children
        if (parentData.children_ids && parentData.children_ids.length > 0) {
          const childrenData = [];
          for (const childId of parentData.children_ids) {
            // Try attendance-grades first, then demo API
            let childData = null;
            const childRes = await fetch(`${BACKEND_URL}/api/attendance-grades/users/${childId}`);
            if (childRes.ok) {
              childData = await childRes.json();
            } else {
              const demoChildRes = await fetch(`${BACKEND_URL}/api/students/${childId}`);
              if (demoChildRes.ok) {
                childData = await demoChildRes.json();
              }
            }
            if (childData) {
              childrenData.push(childData);
            }
          }
          setChildren(childrenData);
          if (childrenData.length > 0) {
            setSelectedChild(childrenData[0]);
          }
        } else if (parentData.child_name) {
          // Demo parent with child info
          const demoChild = {
            id: parentData.child_id || "student-2a-01",
            name: parentData.child_name,
            first_name: parentData.child_name.split(' ')[0],
            last_name: parentData.child_name.split(' ')[1] || '',
            class_name: "Klasa 2A"
          };
          setChildren([demoChild]);
          setSelectedChild(demoChild);
        }
      } else {
        // Create demo parent as last resort
        const demoParent = {
          id: parentId,
          name: "Agron Hoxha",
          first_name: "Agron",
          last_name: "Hoxha",
          email: "agron.hoxha@parent.al"
        };
        setParent(demoParent);
        
        const demoChild = {
          id: "student-2a-01",
          name: "Aldi Hoxha",
          first_name: "Aldi",
          last_name: "Hoxha",
          class_name: "Klasa 2A"
        };
        setChildren([demoChild]);
        setSelectedChild(demoChild);
      }
    } catch (error) {
      console.error("Error loading parent data:", error);
      // Don't show error toast for demo parents - data may not exist
      if (!parentId.startsWith('parent-')) {
        toast.error("Gabim në ngarkimin e të dhënave");
      }
    }
    setLoading(false);
  };

  const loadAttendance = async () => {
    try {
      const res = await fetch(
        `${BACKEND_URL}/api/attendance-grades/attendance?student_id=${selectedChild.id}`
      );
      if (res.ok) {
        const data = await res.json();
        setAttendanceData(data);
      }
    } catch (error) {
      console.error("Error loading attendance:", error);
    }
  };

  const loadGrades = async () => {
    try {
      const res = await fetch(
        `${BACKEND_URL}/api/attendance-grades/grades?student_id=${selectedChild.id}`
      );
      if (res.ok) {
        const data = await res.json();
        setGradesData(data);
      }
    } catch (error) {
      console.error("Error loading grades:", error);
    }
  };

  const handleLogout = () => {
    localStorage.removeItem("token");
    localStorage.removeItem("user");
    navigate("/login");
    toast.success("U shkëputët me sukses");
  };

  const handleSendMessage = async () => {
    if (!messageSubject.trim() || !messageContent.trim()) {
      toast.error("Ju lutem plotësoni të gjitha fushat!");
      return;
    }

    if (!selectedChild) {
      toast.error("Ju lutem zgjidhni një fëmijë!");
      return;
    }

    setSendingMessage(true);
    try {
      const response = await fetch(`${BACKEND_URL}/api/school/messages`, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({
          sender_id: parentId,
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

  const getAttendanceStats = () => {
    const total = attendanceData.length;
    const present = attendanceData.filter(a => a.status === 'present').length;
    const absent = attendanceData.filter(a => a.status === 'absent').length;
    const late = attendanceData.filter(a => a.status === 'late').length;
    const excused = attendanceData.filter(a => a.status === 'excused').length;
    
    return { total, present, absent, late, excused };
  };

  const getGradesBySubject = () => {
    const bySubject = {};
    gradesData.forEach(grade => {
      if (!bySubject[grade.subject_id]) {
        bySubject[grade.subject_id] = [];
      }
      bySubject[grade.subject_id].push(grade);
    });
    return bySubject;
  };

  const getAverageGrade = (grades) => {
    if (grades.length === 0) return '-';
    const sum = grades.reduce((acc, g) => acc + g.grade_value, 0);
    return (sum / grades.length).toFixed(1);
  };

  const getGradeColor = (value) => {
    if (value >= 4) return 'bg-green-100 text-green-800';
    if (value >= 3) return 'bg-blue-100 text-blue-800';
    if (value >= 2) return 'bg-yellow-100 text-yellow-800';
    return 'bg-red-100 text-red-800';
  };

  const getStatusColor = (status) => {
    const colors = {
      present: 'bg-green-100 text-green-800',
      absent: 'bg-red-100 text-red-800',
      late: 'bg-yellow-100 text-yellow-800',
      excused: 'bg-blue-100 text-blue-800'
    };
    return colors[status] || 'bg-gray-100 text-gray-800';
  };

  const getStatusText = (status) => {
    const texts = {
      present: 'Prezent',
      absent: 'Mungon',
      late: 'Vonë',
      excused: 'Arsyetuar'
    };
    return texts[status] || status;
  };

  if (loading) {
    return (
      <div className="min-h-screen bg-gradient-to-b from-blue-50 to-purple-50 flex items-center justify-center">
        <div className="text-2xl">Duke ngarkuar...</div>
      </div>
    );
  }

  const stats = getAttendanceStats();
  const gradesBySubject = getGradesBySubject();

  return (
    <div className="min-h-screen bg-gradient-to-b from-blue-50 to-purple-50">
      {/* Header */}
      <div className="bg-white shadow-md sticky top-0 z-10">
        <div className="max-w-7xl mx-auto px-4 py-4">
          <div className="flex items-center justify-between">
            <button
              onClick={() => navigate("/")}
              className="flex items-center text-gray-600 hover:text-gray-900"
            >
              <ArrowLeft className="w-5 h-5 mr-2" />
              Kryefaqja
            </button>
            
            <div className="text-center">
              <h1 className="text-2xl font-bold text-gray-900">
                👪 {parent?.first_name} {parent?.last_name}
              </h1>
              <p className="text-gray-600">Dashboard Prindi</p>
            </div>

            <Button
              onClick={handleLogout}
              className="bg-red-500 hover:bg-red-600 flex items-center gap-2"
            >
              <LogOut className="w-4 h-4" />
              Dil
            </Button>
          </div>
        </div>
      </div>

      <div className="max-w-7xl mx-auto px-4 py-6">
        {/* Children Selection */}
        {children.length > 0 && (
          <Card className="mb-6">
            <CardContent className="p-4">
              <label className="block text-sm font-medium text-gray-700 mb-2">
                Zgjidhni Fëmijën:
              </label>
              <select
                value={selectedChild?.id || ''}
                onChange={(e) => {
                  const child = children.find(c => c.id === e.target.value);
                  setSelectedChild(child);
                }}
                className="w-full p-3 border-2 border-gray-300 rounded-lg focus:border-blue-500 focus:outline-none"
              >
                {children.map(child => (
                  <option key={child.id} value={child.id}>
                    {child.first_name} {child.last_name}
                  </option>
                ))}
              </select>
            </CardContent>
          </Card>
        )}

        {/* Message Button */}
        <div className="mb-6 flex justify-center">
          <Button
            onClick={() => setShowMessageModal(true)}
            disabled={!selectedChild}
            className="bg-gradient-to-r from-purple-600 to-blue-600 hover:from-purple-700 hover:to-blue-700 text-white px-8 py-6 text-lg shadow-lg"
          >
            <MessageCircle className="w-6 h-6 mr-3" />
            Dërgo Mesazh për Mësuesin
          </Button>
        </div>

        {/* Tabs */}
        <div className="flex justify-center mb-6">
          <div className="bg-white rounded-xl shadow-md p-2 inline-flex">
            <button
              onClick={() => setActiveTab('attendance')}
              className={`px-6 py-3 rounded-lg font-semibold transition-all flex items-center gap-2 ${
                activeTab === 'attendance'
                  ? 'bg-blue-500 text-white'
                  : 'text-gray-600 hover:bg-gray-100'
              }`}
            >
              <Calendar className="w-5 h-5" />
              Mungesat
            </button>
            <button
              onClick={() => setActiveTab('grades')}
              className={`px-6 py-3 rounded-lg font-semibold transition-all flex items-center gap-2 ${
                activeTab === 'grades'
                  ? 'bg-blue-500 text-white'
                  : 'text-gray-600 hover:bg-gray-100'
              }`}
            >
              <BookOpen className="w-5 h-5" />
              Notat
            </button>
          </div>
        </div>

        {/* Content */}
        {activeTab === 'attendance' ? (
          <div className="space-y-6">
            {/* Stats */}
            <div className="grid grid-cols-1 md:grid-cols-4 gap-4">
              <Card>
                <CardContent className="p-6">
                  <div className="text-center">
                    <div className="text-3xl font-bold text-green-600">{stats.present}</div>
                    <div className="text-sm text-gray-600">Prezent</div>
                  </div>
                </CardContent>
              </Card>
              
              <Card>
                <CardContent className="p-6">
                  <div className="text-center">
                    <div className="text-3xl font-bold text-red-600">{stats.absent}</div>
                    <div className="text-sm text-gray-600">Mungon</div>
                  </div>
                </CardContent>
              </Card>
              
              <Card>
                <CardContent className="p-6">
                  <div className="text-center">
                    <div className="text-3xl font-bold text-yellow-600">{stats.late}</div>
                    <div className="text-sm text-gray-600">Vonë</div>
                  </div>
                </CardContent>
              </Card>
              
              <Card>
                <CardContent className="p-6">
                  <div className="text-center">
                    <div className="text-3xl font-bold text-blue-600">{stats.excused}</div>
                    <div className="text-sm text-gray-600">Arsyetuar</div>
                  </div>
                </CardContent>
              </Card>
            </div>

            {/* Attendance List */}
            <Card>
              <CardContent className="p-6">
                <h3 className="text-xl font-bold mb-4">Historiku i Mungesave</h3>
                
                {attendanceData.length === 0 ? (
                  <p className="text-gray-500 text-center py-8">Nuk ka të dhëna</p>
                ) : (
                  <div className="space-y-2">
                    {attendanceData.slice().reverse().map((record, idx) => (
                      <div key={idx} className="flex items-center justify-between p-4 bg-gray-50 rounded-lg">
                        <div>
                          <div className="font-semibold">{record.date}</div>
                          {record.notes && (
                            <div className="text-sm text-gray-600">{record.notes}</div>
                          )}
                        </div>
                        <span className={`px-4 py-2 rounded-full text-sm font-semibold ${getStatusColor(record.status)}`}>
                          {getStatusText(record.status)}
                        </span>
                      </div>
                    ))}
                  </div>
                )}
              </CardContent>
            </Card>
          </div>
        ) : (
          <div className="space-y-6">
            {/* Grades by Subject */}
            {Object.keys(gradesBySubject).length === 0 ? (
              <Card>
                <CardContent className="p-8">
                  <p className="text-gray-500 text-center">Nuk ka nota akoma</p>
                </CardContent>
              </Card>
            ) : (
              Object.entries(gradesBySubject).map(([subjectId, grades]) => (
                <Card key={subjectId}>
                  <CardContent className="p-6">
                    <div className="flex items-center justify-between mb-4">
                      <h3 className="text-xl font-bold">
                        {subjects[subjectId] || subjectId}
                      </h3>
                      <div className="text-right">
                        <div className="text-sm text-gray-600">Mesatarja</div>
                        <div className="text-3xl font-bold text-blue-600">
                          {getAverageGrade(grades)}
                        </div>
                      </div>
                    </div>
                    
                    <div className="space-y-2">
                      {grades.map((grade, idx) => (
                        <div key={idx} className="flex items-center justify-between p-4 bg-gray-50 rounded-lg">
                          <div>
                            <div className="font-semibold">{grade.description || grade.grade_type}</div>
                            <div className="text-sm text-gray-600">{grade.date}</div>
                          </div>
                          <span className={`px-4 py-2 rounded-full text-lg font-bold ${getGradeColor(grade.grade_value)}`}>
                            {grade.grade_value}/5
                          </span>
                        </div>
                      ))}
                    </div>
                  </CardContent>
                </Card>
              ))
            )}
          </div>
        )}
      </div>

      {/* Message Modal */}
      {showMessageModal && (
        <div className="fixed inset-0 bg-black bg-opacity-50 flex items-center justify-center z-50 p-4">
          <div className="bg-white rounded-xl shadow-2xl max-w-2xl w-full max-h-[90vh] overflow-y-auto">
            <div className="bg-gradient-to-r from-purple-600 to-blue-600 text-white p-6 rounded-t-xl">
              <div className="flex items-center justify-between">
                <h2 className="text-2xl font-bold flex items-center gap-3">
                  <MessageCircle className="w-7 h-7" />
                  Mesazh për Mësuesin
                </h2>
                <button
                  onClick={() => setShowMessageModal(false)}
                  className="text-white hover:bg-white hover:bg-opacity-20 rounded-full p-2 transition-all"
                >
                  <svg className="w-6 h-6" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                    <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M6 18L18 6M6 6l12 12" />
                  </svg>
                </button>
              </div>
              <p className="text-blue-100 mt-2">
                Për: {selectedChild?.first_name} {selectedChild?.last_name}
              </p>
            </div>

            <div className="p-6 space-y-6">
              <div>
                <label className="block text-sm font-semibold text-gray-700 mb-2">
                  Tema e Mesazhit:
                </label>
                <input
                  type="text"
                  value={messageSubject}
                  onChange={(e) => setMessageSubject(e.target.value)}
                  placeholder="P.sh: Pyetje për detyrat e shtëpisë"
                  className="w-full p-3 border-2 border-gray-300 rounded-lg focus:border-purple-500 focus:outline-none transition-all"
                />
              </div>

              <div>
                <label className="block text-sm font-semibold text-gray-700 mb-2">
                  Mesazhi:
                </label>
                <textarea
                  value={messageContent}
                  onChange={(e) => setMessageContent(e.target.value)}
                  placeholder="Shkruani mesazhin tuaj këtu..."
                  rows={8}
                  className="w-full p-3 border-2 border-gray-300 rounded-lg focus:border-purple-500 focus:outline-none transition-all resize-none"
                />
              </div>

              <div className="flex gap-3">
                <Button
                  onClick={() => setShowMessageModal(false)}
                  className="flex-1 bg-gray-200 hover:bg-gray-300 text-gray-800"
                >
                  Anulo
                </Button>
                <Button
                  onClick={handleSendMessage}
                  disabled={sendingMessage || !messageSubject.trim() || !messageContent.trim()}
                  className="flex-1 bg-gradient-to-r from-purple-600 to-blue-600 hover:from-purple-700 hover:to-blue-700 text-white"
                >
                  {sendingMessage ? (
                    <>
                      <span className="animate-spin mr-2">⏳</span>
                      Duke dërguar...
                    </>
                  ) : (
                    <>
                      <MessageCircle className="w-5 h-5 mr-2" />
                      Dërgo Mesazhin
                    </>
                  )}
                </Button>
              </div>
            </div>
          </div>
        </div>
      )}
    </div>
  );
}
