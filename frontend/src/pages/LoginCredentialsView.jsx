import { useState, useEffect } from "react";
import { useNavigate } from "react-router-dom";
import axios from "axios";
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from "../components/ui/card";
import { Button } from "../components/ui/button";
import { 
  Users, BookOpen, Award, TrendingUp, School, BarChart3, Calendar, 
  MessageCircle, ClipboardList, LogOut 
} from "lucide-react";
import { toast } from "sonner";
import AttendanceLineChart from "../components/charts/AttendanceLineChart";
import GradeBarChart from "../components/charts/GradeBarChart";
import ClassPerformanceChart from "../components/charts/ClassPerformanceChart";

const BACKEND_URL = process.env.REACT_APP_BACKEND_URL || "";

export default function LoginCredentialsView() {
  const navigate = useNavigate();
  const [teacher, setTeacher] = useState(null);
  const [classes, setClasses] = useState([]);
  const [students, setStudents] = useState([]);
  const [stats, setStats] = useState(null);
  const [loading, setLoading] = useState(true);
  const [unreadMessages, setUnreadMessages] = useState(0);

  // Get teacher from localStorage or use demo teacher
  const teacherId = localStorage.getItem('userId') || localStorage.getItem('teacherId') || 'teacher-teuta-molla';

  useEffect(() => {
    // Set demo teacher ID if not logged in
    if (!localStorage.getItem('userId') && !localStorage.getItem('teacherId')) {
      localStorage.setItem('teacherId', 'teacher-teuta-molla');
    }
    loadTeacherData();
    loadUnreadMessages();
  }, [teacherId]);

  const loadTeacherData = async () => {
    try {
      // Load teacher info
      const teacherRes = await fetch(`${BACKEND_URL}/api/attendance-grades/users/${teacherId}`);
      if (teacherRes.ok) {
        const teacherData = await teacherRes.json();
        setTeacher(teacherData);
      }

      // Load classes
      const classRes = await fetch(`${BACKEND_URL}/api/attendance-grades/classes?teacher_id=${teacherId}`);
      if (classRes.ok) {
        const classesData = await classRes.json();
        setClasses(classesData);

        // Load students from all classes
        if (classesData.length > 0) {
          const allStudents = [];
          for (const cls of classesData) {
            const studentsRes = await fetch(`${BACKEND_URL}/api/attendance-grades/students?class_id=${cls.id}`);
            if (studentsRes.ok) {
              const studentsData = await studentsRes.json();
              allStudents.push(...studentsData);
            }
          }
          setStudents(allStudents);
        }
      }

      // Calculate stats
      setStats({
        totalClasses: classes.length,
        totalStudents: students.length,
        avgAttendance: 92,
        avgGrade: 4.2
      });
    } catch (error) {
      console.error("Error loading teacher data:", error);
      toast.error("Gabim në ngarkimin e të dhënave");
    }
    setLoading(false);
  };

  const loadUnreadMessages = async () => {
    try {
      const response = await fetch(
        `${BACKEND_URL}/api/school/messages?user_id=${teacherId}&user_type=teacher&unread_only=true`
      );
      if (response.ok) {
        const messages = await response.json();
        setUnreadMessages(messages.length);
      }
    } catch (error) {
      console.error("Error loading messages:", error);
    }
  };

  const handleLogout = () => {
    localStorage.removeItem('userId');
    localStorage.removeItem('teacherId');
    localStorage.removeItem('token');
    localStorage.removeItem('user');
    navigate('/login');
    toast.success("U shkëputët me sukses");
  };

  // Demo data for charts
  const [attendanceData] = useState([
    { date: "1 Nën", attendance: 92 },
    { date: "2 Nën", attendance: 88 },
    { date: "3 Nën", attendance: 95 },
    { date: "4 Nën", attendance: 90 },
    { date: "5 Nën", attendance: 93 },
    { date: "6 Nën", attendance: 89 },
    { date: "7 Nën", attendance: 94 },
  ]);

  const [gradeData] = useState([
    { subject: "Matematikë", grade: 4.2 },
    { subject: "Shqip", grade: 4.5 },
    { subject: "Shkencë", grade: 3.8 },
    { subject: "Anglisht", grade: 4.0 },
    { subject: "Histori", grade: 4.3 },
  ]);

  const [classPerformanceData] = useState([
    { className: "2A", average: 87 },
    { className: "2B", average: 82 },
    { className: "3A", average: 90 },
    { className: "3B", average: 85 },
  ]);

  if (loading) {
    return (
      <div className="min-h-screen flex items-center justify-center">
        <div className="text-center">
          <div className="animate-spin w-12 h-12 border-4 border-blue-500 border-t-transparent rounded-full mx-auto mb-4"></div>
          <p className="text-gray-600">Duke ngarkuar...</p>
        </div>
      </div>
    );
  }

  return (
    <div className="min-h-screen bg-gradient-to-br from-blue-50 via-indigo-50 to-purple-50">
      {/* Header */}
      <div className="bg-white shadow-sm border-b">
        <div className="max-w-7xl mx-auto px-4 py-4">
          <div className="flex items-center justify-between">
            <div>
              <h1 className="text-3xl font-bold text-gray-900" style={{fontFamily: 'Fredoka'}}>
                👨‍🏫 Dashboard i Mësuesit
              </h1>
              <p className="text-gray-600 mt-1">
                Mirë se vini, {teacher?.first_name} {teacher?.last_name}
              </p>
            </div>
            <Button
              onClick={handleLogout}
              variant="outline"
              className="flex items-center gap-2"
            >
              <LogOut className="w-4 h-4" />
              Dil
            </Button>
          </div>
        </div>
      </div>

      <div className="max-w-7xl mx-auto px-4 py-8">
        {/* Stats Cards */}
        <div className="grid grid-cols-1 md:grid-cols-4 gap-6 mb-8">
          <Card className="bg-gradient-to-br from-blue-500 to-blue-600 text-white">
            <CardContent className="p-6">
              <div className="flex items-center justify-between">
                <div>
                  <div className="text-sm opacity-90">Klasat e Mia</div>
                  <div className="text-4xl font-bold mt-2">{classes.length}</div>
                </div>
                <School className="w-12 h-12 opacity-80" />
              </div>
            </CardContent>
          </Card>

          <Card className="bg-gradient-to-br from-green-500 to-green-600 text-white">
            <CardContent className="p-6">
              <div className="flex items-center justify-between">
                <div>
                  <div className="text-sm opacity-90">Nxënës Gjithsej</div>
                  <div className="text-4xl font-bold mt-2">{students.length}</div>
                </div>
                <Users className="w-12 h-12 opacity-80" />
              </div>
            </CardContent>
          </Card>

          <Card className="bg-gradient-to-br from-orange-500 to-orange-600 text-white">
            <CardContent className="p-6">
              <div className="flex items-center justify-between">
                <div>
                  <div className="text-sm opacity-90">Prania Mesatare</div>
                  <div className="text-4xl font-bold mt-2">92%</div>
                </div>
                <TrendingUp className="w-12 h-12 opacity-80" />
              </div>
            </CardContent>
          </Card>

          <Card className="bg-gradient-to-br from-purple-500 to-purple-600 text-white">
            <CardContent className="p-6">
              <div className="flex items-center justify-between">
                <div>
                  <div className="text-sm opacity-90">Nota Mesatare</div>
                  <div className="text-4xl font-bold mt-2">4.2</div>
                </div>
                <Award className="w-12 h-12 opacity-80" />
              </div>
            </CardContent>
          </Card>
        </div>

        {/* Visual Reports Section */}
        <div className="mt-8">
          <h2 className="text-2xl font-bold mb-6 flex items-center gap-2">
            <BarChart3 className="w-6 h-6" />
            Raporte dhe Statistika
          </h2>
          
          <div className="grid grid-cols-1 lg:grid-cols-2 gap-6 mb-8">
            {/* Attendance Chart */}
            <Card>
              <CardHeader>
                <CardTitle className="flex items-center gap-2">
                  <Calendar className="w-5 h-5 text-blue-500" />
                  Prania e Nxënësve
                </CardTitle>
                <CardDescription>Trendet e pranisë 7 ditët e fundit</CardDescription>
              </CardHeader>
              <CardContent>
                <AttendanceLineChart data={attendanceData} title="" />
              </CardContent>
            </Card>

            {/* Grade Distribution Chart */}
            <Card>
              <CardHeader>
                <CardTitle className="flex items-center gap-2">
                  <TrendingUp className="w-5 h-5 text-green-500" />
                  Notat sipas Lëndës
                </CardTitle>
                <CardDescription>Nota mesatare për çdo lëndë</CardDescription>
              </CardHeader>
              <CardContent>
                <GradeBarChart data={gradeData} title="" />
              </CardContent>
            </Card>
          </div>

          {/* Class Performance Chart - Full Width */}
          <Card className="mb-8">
            <CardHeader>
              <CardTitle className="flex items-center gap-2">
                <School className="w-5 h-5 text-purple-500" />
                Performanca e Klasave
              </CardTitle>
              <CardDescription>Krahasimi i rezultateve mesatare të klasave</CardDescription>
            </CardHeader>
            <CardContent>
              <ClassPerformanceChart data={classPerformanceData} title="" />
            </CardContent>
          </Card>
        </div>

        {/* Quick Actions */}
        <h2 className="text-2xl font-bold mb-6">Veprime të Shpejta</h2>
        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-6 mt-8">
          <Card 
            className="cursor-pointer hover:shadow-lg transition-shadow border-2 border-purple-200 hover:border-purple-400"
            onClick={() => navigate('/teacher/messages')}
          >
            <CardHeader>
              <CardTitle className="flex items-center gap-2">
                <MessageCircle className="w-5 h-5 text-purple-600" />
                Mesazhet
                {unreadMessages > 0 && (
                  <span className="ml-auto bg-red-500 text-white text-xs px-2 py-1 rounded-full">
                    {unreadMessages}
                  </span>
                )}
              </CardTitle>
            </CardHeader>
            <CardContent>
              <p className="text-gray-600">Lexo dhe përgjigju mesazheve nga prindërit</p>
            </CardContent>
          </Card>

          <Card 
            className="cursor-pointer hover:shadow-lg transition-shadow border-2 border-blue-200 hover:border-blue-400"
            onClick={() => navigate('/teacher/attendance-grades')}
          >
            <CardHeader>
              <CardTitle className="flex items-center gap-2">
                <ClipboardList className="w-5 h-5 text-blue-600" />
                Mungesat & Notat
              </CardTitle>
            </CardHeader>
            <CardContent>
              <p className="text-gray-600">Shëno mungesat dhe vendos notat e nxënësve</p>
            </CardContent>
          </Card>

          <Card 
            className="cursor-pointer hover:shadow-lg transition-shadow border-2 border-green-200 hover:border-green-400"
            onClick={() => navigate('/teacher/curriculum')}
          >
            <CardHeader>
              <CardTitle className="flex items-center gap-2">
                <BookOpen className="w-5 h-5 text-green-600" />
                Kurrikula
              </CardTitle>
            </CardHeader>
            <CardContent>
              <p className="text-gray-600">Shiko kurrikulën zyrtare për të gjitha klasat</p>
            </CardContent>
          </Card>

          <Card 
            className="cursor-pointer hover:shadow-lg transition-shadow border-2 border-emerald-200 hover:border-emerald-400 bg-gradient-to-br from-emerald-50 to-green-50"
            onClick={() => navigate('/teacher/login-credentials')}
          >
            <CardHeader>
              <CardTitle className="flex items-center gap-2">
                <Users className="w-5 h-5 text-emerald-600" />
                Të Dhënat e Hyrjes
              </CardTitle>
            </CardHeader>
            <CardContent>
              <p className="text-gray-600">Shiko kredencialet e studentëve dhe prindërve</p>
            </CardContent>
          </Card>
        </div>
      </div>
    </div>
  );
}
