import { useState, useEffect } from "react";
import { useNavigate } from "react-router-dom";
import axios from "axios";
import { API } from "../App";
import { Button } from "../components/ui/button";
import { Input } from "../components/ui/input";
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from "../components/ui/card";
import { Users, BookOpen, Award, TrendingUp, Plus, School, BarChart3, Calendar, MessageCircle, UserCheck } from "lucide-react";
import { toast } from "sonner";
import AttendanceLineChart from "../components/charts/AttendanceLineChart";
import GradeBarChart from "../components/charts/GradeBarChart";
import ClassPerformanceChart from "../components/charts/ClassPerformanceChart";

export default function TeacherDashboard() {
  const navigate = useNavigate();
  const [teacher, setTeacher] = useState(null);
  const [classes, setClasses] = useState([]);
  const [students, setStudents] = useState([]);
  const [stats, setStats] = useState(null);
  const [loading, setLoading] = useState(true);
  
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
  
  // Modal state for creating class
  const [showCreateClassModal, setShowCreateClassModal] = useState(false);
  const [newClass, setNewClass] = useState({
    grade: "",
    section: "",
    academicYear: "2024-2025"
  });

  useEffect(() => {
    // Check if teacher is logged in
    let teacherData = localStorage.getItem("albot_teacher");
    if (!teacherData) {
      // Create teacher for Klasa 2A
      const demoTeacher = {
        id: "teacher-albot-1",
        name: "Mësuesi ALBOT",
        email: "mesues@albot.edu",
        school_id: "shkolla-albot",
        school_name: "Shkolla Fillore ALBOT EDU"
      };
      localStorage.setItem("albot_teacher", JSON.stringify(demoTeacher));
      teacherData = JSON.stringify(demoTeacher);
    }
    
    setTeacher(JSON.parse(teacherData));
    loadDashboardData(JSON.parse(teacherData));
  }, []);

  const loadDashboardData = async (teacherData) => {
    try {
      const [classesRes, studentsRes] = await Promise.all([
        axios.get(`${API}/school/classes`, { params: { school_id: teacherData.school_id } }),
        axios.get(`${API}/school/students`, { params: { school_id: teacherData.school_id } })
      ]);
      
      setClasses(classesRes.data);
      setStudents(studentsRes.data);
      
      // Calculate basic stats
      const totalStudents = studentsRes.data.length;
      const totalClasses = classesRes.data.length;
      
      setStats({
        totalClasses,
        totalStudents,
        avgStudentsPerClass: totalClasses > 0 ? Math.round(totalStudents / totalClasses) : 0
      });
      
    } catch (error) {
      console.error(error);
      toast.error("Gabim në ngarkimin e të dhënave");
    }
    setLoading(false);
  };

  if (loading || !teacher) {
    return (
      <div className="min-h-screen flex items-center justify-center">
        <div className="animate-spin w-12 h-12 border-4 border-blue-500 border-t-transparent rounded-full"></div>
      </div>
    );
  }

  return (
    <div className="min-h-screen bg-gradient-to-br from-blue-50 via-indigo-50 to-purple-50">
      {/* Header */}
      <div className="bg-white border-b">
        <div className="container mx-auto px-4 py-6">
          <div className="flex items-center justify-between">
            <div>
              <h1 className="text-3xl font-bold" style={{fontFamily: 'Fredoka'}}>
                Mirë se vini, {teacher.name}
              </h1>
              <p className="text-gray-600 mt-1">Panel Mësuesi - ALBOT EDU</p>
            </div>
            <Button
              variant="outline"
              onClick={() => {
                localStorage.removeItem("albot_teacher");
                navigate("/");
              }}
            >
              Dil
            </Button>
          </div>
        </div>
      </div>

      <div className="container mx-auto px-4 py-8">
        {/* Stats Cards */}
        <div className="grid grid-cols-1 md:grid-cols-3 gap-6 mb-8">
          <Card>
            <CardHeader className="flex flex-row items-center justify-between space-y-0 pb-2">
              <CardTitle className="text-sm font-medium">Klasa</CardTitle>
              <School className="h-4 w-4 text-muted-foreground" />
            </CardHeader>
            <CardContent>
              <div className="text-2xl font-bold">{stats?.totalClasses || 0}</div>
              <p className="text-xs text-muted-foreground mt-1">
                Totali i klasave
              </p>
            </CardContent>
          </Card>

          <Card>
            <CardHeader className="flex flex-row items-center justify-between space-y-0 pb-2">
              <CardTitle className="text-sm font-medium">Nxënës</CardTitle>
              <Users className="h-4 w-4 text-muted-foreground" />
            </CardHeader>
            <CardContent>
              <div className="text-2xl font-bold">{stats?.totalStudents || 0}</div>
              <p className="text-xs text-muted-foreground mt-1">
                Totali i nxënësve
              </p>
            </CardContent>
          </Card>

          <Card>
            <CardHeader className="flex flex-row items-center justify-between space-y-0 pb-2">
              <CardTitle className="text-sm font-medium">Mesatare</CardTitle>
              <TrendingUp className="h-4 w-4 text-muted-foreground" />
            </CardHeader>
            <CardContent>
              <div className="text-2xl font-bold">{stats?.avgStudentsPerClass || 0}</div>
              <p className="text-xs text-muted-foreground mt-1">
                Nxënës për klasë
              </p>
            </CardContent>
          </Card>
        </div>

        {/* Classes List */}
        <Card>
          <CardHeader>
            <div className="flex items-center justify-between">
              <div>
                <CardTitle>Klasat e Mia</CardTitle>
                <CardDescription>Menaxho klasat dhe nxënësit</CardDescription>
              </div>
              <Button onClick={() => navigate("/teacher/classes/create")}>
                <Plus className="w-4 h-4 mr-2" />
                Krijo Klasë
              </Button>
            </div>
          </CardHeader>
          <CardContent>
            {classes.length === 0 ? (
              <div className="text-center py-12">
                <School className="w-16 h-16 mx-auto text-gray-300 mb-4" />
                <p className="text-gray-500">Nuk ka klasa ende</p>
                <Button className="mt-4" onClick={() => navigate("/teacher/classes/create")}>
                  Krijo klasën e parë
                </Button>
              </div>
            ) : (
              <div className="space-y-3">
                {classes.map((cls) => (
                  <div
                    key={cls.id}
                    className="flex items-center justify-between p-4 border rounded-lg hover:bg-gray-50 transition-colors"
                  >
                    <div className="flex-1 cursor-pointer" onClick={() => navigate(`/teacher/classes/${cls.id}`)}>
                      <h3 className="font-semibold text-lg">
                        Klasa {cls.grade}{cls.section}
                      </h3>
                      <p className="text-sm text-gray-600">
                        Viti shkollor: {cls.academic_year}
                      </p>
                    </div>
                    <div className="flex items-center gap-3">
                      <div className="text-right">
                        <div className="text-2xl font-bold text-blue-600">
                          {cls.student_count}
                        </div>
                        <p className="text-xs text-gray-500">nxënës</p>
                      </div>
                      <Button
                        variant="outline"
                        size="sm"
                        onClick={(e) => {
                          e.stopPropagation();
                          navigate(`/teacher/timetable/${cls.id}`);
                        }}
                      >
                        📅 Orari
                      </Button>
                    </div>
                  </div>
                ))}
              </div>
            )}
          </CardContent>
        </Card>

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
        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-6 mt-8">
          <Card className="cursor-pointer hover:shadow-lg transition-shadow" onClick={() => navigate("/teacher/messages")}>
            <CardHeader>
              <CardTitle className="flex items-center gap-2">
                <MessageCircle className="w-5 h-5" />
                Mesazhet
              </CardTitle>
            </CardHeader>
            <CardContent>
              <p className="text-gray-600">Lexo dhe përgjigju mesazheve nga prindërit</p>
            </CardContent>
          </Card>

          <Card className="cursor-pointer hover:shadow-lg transition-shadow" onClick={() => navigate("/teacher/curriculum")}>
            <CardHeader>
              <CardTitle className="flex items-center gap-2">
                <BookOpen className="w-5 h-5" />
                Kurrikula
              </CardTitle>
            </CardHeader>
            <CardContent>
              <p className="text-gray-600">Shiko kurrikulën zyrtare për të gjitha klasat</p>
            </CardContent>
          </Card>

          <Card className="cursor-pointer hover:shadow-lg transition-shadow" onClick={() => navigate("/teacher/assignments")}>
            <CardHeader>
              <CardTitle className="flex items-center gap-2">
                <Award className="w-5 h-5" />
                Detyra
              </CardTitle>
            </CardHeader>
            <CardContent>
              <p className="text-gray-600">Cakto detyra dhe kuize për nxënësit</p>
            </CardContent>
          </Card>

          <Card className="cursor-pointer hover:shadow-lg transition-shadow bg-gradient-to-br from-green-50 to-emerald-50 border-green-200" onClick={() => navigate("/teacher/login-credentials")}>
            <CardHeader>
              <CardTitle className="flex items-center gap-2 text-green-700">
                <UserCheck className="w-5 h-5" />
                Të Dhënat e Hyrjes
              </CardTitle>
            </CardHeader>
            <CardContent>
              <p className="text-green-600">Shiko kredencialet e studentëve dhe prindërve</p>
            </CardContent>
          </Card>
        </div>
      </div>
    </div>
  );
}