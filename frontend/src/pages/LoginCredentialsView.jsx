import { useState, useEffect } from "react";
import { useNavigate } from "react-router-dom";
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from "../components/ui/card";
import { Button } from "../components/ui/button";
import { 
  Users, BookOpen, Award, TrendingUp, School, BarChart3, Calendar, 
  MessageCircle, ClipboardList, LogOut, Copy, Check, Download, Printer,
  Eye, EyeOff, User
} from "lucide-react";
import { toast } from "sonner";
import AttendanceLineChart from "../components/charts/AttendanceLineChart";
import GradeBarChart from "../components/charts/GradeBarChart";
import ClassPerformanceChart from "../components/charts/ClassPerformanceChart";

const BACKEND_URL = process.env.REACT_APP_BACKEND_URL || "";
// Build timestamp: 2024-12-12T18:30:00 - Force cache invalidation

export default function LoginCredentialsView() {
  const navigate = useNavigate();
  const [activeTab, setActiveTab] = useState('dashboard');
  const [loading, setLoading] = useState(true);
  const [copiedId, setCopiedId] = useState(null);
  const [showPasswords, setShowPasswords] = useState(false);
  
  // Teacher and class data
  const [teacher, setTeacher] = useState({
    id: "teacher-klasa-2a",
    first_name: "Teuta",
    last_name: "Molla",
    email: "teuta.molla@albotedu.al",
    school_name: "Shkolla Fillore 'Skënderbeu'",
    class_name: "Klasa 2A"
  });
  
  // Demo students for Klasa 2A
  const [students] = useState([
    { id: "student-2a-01", name: "Aldi Hoxha", email: "aldi.hoxha@student.al", password: "aldi2024" },
    { id: "student-2a-02", name: "Besa Kelmendi", email: "besa.kelmendi@student.al", password: "besa2024" },
    { id: "student-2a-03", name: "Drini Berisha", email: "drini.berisha@student.al", password: "drini2024" },
    { id: "student-2a-04", name: "Era Gashi", email: "era.gashi@student.al", password: "era2024" },
    { id: "student-2a-05", name: "Fiona Morina", email: "fiona.morina@student.al", password: "fiona2024" },
    { id: "student-2a-06", name: "Genti Rexhepi", email: "genti.rexhepi@student.al", password: "genti2024" },
    { id: "student-2a-07", name: "Hana Shala", email: "hana.shala@student.al", password: "hana2024" },
    { id: "student-2a-08", name: "Ilir Krasniqi", email: "ilir.krasniqi@student.al", password: "ilir2024" },
    { id: "student-2a-09", name: "Jeta Mustafa", email: "jeta.mustafa@student.al", password: "jeta2024" },
    { id: "student-2a-10", name: "Klea Ahmeti", email: "klea.ahmeti@student.al", password: "klea2024" },
    { id: "student-2a-11", name: "Luan Dervishi", email: "luan.dervishi@student.al", password: "luan2024" },
  ]);

  // Demo parents
  const [parents] = useState([
    { id: "parent-aldi", name: "Agron Hoxha (Prindi i Aldi)", email: "agron.hoxha@parent.al", password: "agron2024", child: "Aldi Hoxha" },
    { id: "parent-besa", name: "Blerta Kelmendi (Prindi i Besa)", email: "blerta.kelmendi@parent.al", password: "blerta2024", child: "Besa Kelmendi" },
    { id: "parent-drini", name: "Dardan Berisha (Prindi i Drini)", email: "dardan.berisha@parent.al", password: "dardan2024", child: "Drini Berisha" },
  ]);

  // Chart data
  const [attendanceData] = useState([
    { date: "Hën", attendance: 95 },
    { date: "Mar", attendance: 92 },
    { date: "Mër", attendance: 98 },
    { date: "Enj", attendance: 90 },
    { date: "Pre", attendance: 94 },
  ]);

  const [gradeData] = useState([
    { subject: "Matematikë", grade: 4.5 },
    { subject: "Shqip", grade: 4.3 },
    { subject: "Shkencë", grade: 4.0 },
    { subject: "Anglisht", grade: 3.8 },
  ]);

  const [classPerformanceData] = useState([
    { className: "2A", average: 87 },
    { className: "2B", average: 82 },
  ]);

  useEffect(() => {
    // Simulate loading
    setTimeout(() => setLoading(false), 500);
  }, []);

  const copyToClipboard = (text, id) => {
    navigator.clipboard.writeText(text);
    setCopiedId(id);
    toast.success('U kopjua!');
    setTimeout(() => setCopiedId(null), 2000);
  };

  const handlePrint = () => {
    window.print();
  };

  const exportToCSV = () => {
    let csv = 'Roli,Emri,Email,Password\n';
    students.forEach(student => {
      csv += `Nxënës,${student.name},${student.email},${student.password}\n`;
    });
    parents.forEach(parent => {
      csv += `Prind,${parent.name},${parent.email},${parent.password}\n`;
    });
    const blob = new Blob([csv], { type: 'text/csv' });
    const url = window.URL.createObjectURL(blob);
    const a = document.createElement('a');
    a.href = url;
    a.download = 'kredencialet-klasa-2a.csv';
    a.click();
    window.URL.revokeObjectURL(url);
    toast.success('CSV u shkarkua!');
  };

  const handleLogout = () => {
    localStorage.removeItem('userId');
    localStorage.removeItem('teacherId');
    localStorage.removeItem('token');
    localStorage.removeItem('user');
    navigate('/');
    toast.success("U shkëputët me sukses");
  };

  if (loading) {
    return (
      <div className="min-h-screen flex items-center justify-center bg-gradient-to-br from-blue-50 via-indigo-50 to-purple-50">
        <div className="text-center">
          <div className="animate-spin w-12 h-12 border-4 border-blue-500 border-t-transparent rounded-full mx-auto mb-4"></div>
          <p className="text-gray-600">Duke ngarkuar...</p>
        </div>
      </div>
    );
  }

  return (
    <div className="min-h-screen bg-gradient-to-br from-blue-50 via-indigo-50 to-purple-50 print:bg-white">
      {/* Header - Don't print */}
      <div className="bg-white shadow-sm border-b print:hidden">
        <div className="max-w-7xl mx-auto px-4 py-4">
          <div className="flex items-center justify-between">
            <div>
              <h1 className="text-3xl font-bold text-gray-900" style={{fontFamily: 'Fredoka'}}>
                👨‍🏫 Panel Mësuesi - Klasa 2A
              </h1>
              <p className="text-gray-600 mt-1">
                Mirë se vini, {teacher.first_name} {teacher.last_name} • {teacher.school_name}
              </p>
            </div>
            <Button variant="outline" onClick={handleLogout} className="flex items-center gap-2">
              <LogOut className="w-4 h-4" />
              Dil
            </Button>
          </div>
        </div>
      </div>

      {/* Tab Navigation - Don't print */}
      <div className="bg-white border-b print:hidden">
        <div className="max-w-7xl mx-auto px-4">
          <div className="flex gap-4">
            <button
              onClick={() => setActiveTab('dashboard')}
              className={`py-4 px-6 font-medium border-b-2 transition-colors ${
                activeTab === 'dashboard' 
                  ? 'border-blue-500 text-blue-600' 
                  : 'border-transparent text-gray-500 hover:text-gray-700'
              }`}
            >
              📊 Dashboard
            </button>
            <button
              onClick={() => setActiveTab('credentials')}
              className={`py-4 px-6 font-medium border-b-2 transition-colors ${
                activeTab === 'credentials' 
                  ? 'border-blue-500 text-blue-600' 
                  : 'border-transparent text-gray-500 hover:text-gray-700'
              }`}
            >
              🔐 Kredencialet e Hyrjes
            </button>
          </div>
        </div>
      </div>

      <div className="max-w-7xl mx-auto px-4 py-8">
        {activeTab === 'dashboard' ? (
          <>
            {/* Stats Cards */}
            <div className="grid grid-cols-1 md:grid-cols-4 gap-6 mb-8">
              <Card className="bg-gradient-to-br from-blue-500 to-blue-600 text-white">
                <CardContent className="p-6">
                  <div className="flex items-center justify-between">
                    <div>
                      <p className="text-blue-100 text-sm">Nxënës</p>
                      <p className="text-3xl font-bold">{students.length}</p>
                    </div>
                    <Users className="w-10 h-10 text-blue-200" />
                  </div>
                </CardContent>
              </Card>

              <Card className="bg-gradient-to-br from-green-500 to-green-600 text-white">
                <CardContent className="p-6">
                  <div className="flex items-center justify-between">
                    <div>
                      <p className="text-green-100 text-sm">Prezenca Mesatare</p>
                      <p className="text-3xl font-bold">94%</p>
                    </div>
                    <Calendar className="w-10 h-10 text-green-200" />
                  </div>
                </CardContent>
              </Card>

              <Card className="bg-gradient-to-br from-purple-500 to-purple-600 text-white">
                <CardContent className="p-6">
                  <div className="flex items-center justify-between">
                    <div>
                      <p className="text-purple-100 text-sm">Nota Mesatare</p>
                      <p className="text-3xl font-bold">4.2</p>
                    </div>
                    <Award className="w-10 h-10 text-purple-200" />
                  </div>
                </CardContent>
              </Card>

              <Card className="bg-gradient-to-br from-orange-500 to-orange-600 text-white">
                <CardContent className="p-6">
                  <div className="flex items-center justify-between">
                    <div>
                      <p className="text-orange-100 text-sm">Kuize të Kryera</p>
                      <p className="text-3xl font-bold">45</p>
                    </div>
                    <BookOpen className="w-10 h-10 text-orange-200" />
                  </div>
                </CardContent>
              </Card>
            </div>

            {/* Charts */}
            <div className="grid grid-cols-1 lg:grid-cols-2 gap-6 mb-8">
              <Card>
                <CardHeader>
                  <CardTitle className="flex items-center gap-2">
                    <Calendar className="w-5 h-5" />
                    Prezenca Javore
                  </CardTitle>
                </CardHeader>
                <CardContent>
                  <AttendanceLineChart data={attendanceData} />
                </CardContent>
              </Card>

              <Card>
                <CardHeader>
                  <CardTitle className="flex items-center gap-2">
                    <BarChart3 className="w-5 h-5" />
                    Notat sipas Lëndës
                  </CardTitle>
                </CardHeader>
                <CardContent>
                  <GradeBarChart data={gradeData} />
                </CardContent>
              </Card>
            </div>

            {/* Student List */}
            <Card>
              <CardHeader>
                <CardTitle className="flex items-center gap-2">
                  <Users className="w-5 h-5" />
                  Lista e Nxënësve - Klasa 2A
                </CardTitle>
                <CardDescription>
                  {students.length} nxënës të regjistruar
                </CardDescription>
              </CardHeader>
              <CardContent>
                <div className="overflow-x-auto">
                  <table className="w-full">
                    <thead>
                      <tr className="border-b bg-gray-50">
                        <th className="text-left py-3 px-4 font-semibold">#</th>
                        <th className="text-left py-3 px-4 font-semibold">Emri</th>
                        <th className="text-left py-3 px-4 font-semibold">Email</th>
                        <th className="text-left py-3 px-4 font-semibold">Prezenca</th>
                        <th className="text-left py-3 px-4 font-semibold">Nota Mesatare</th>
                      </tr>
                    </thead>
                    <tbody>
                      {students.map((student, index) => (
                        <tr key={student.id} className="border-b hover:bg-gray-50">
                          <td className="py-3 px-4">{index + 1}</td>
                          <td className="py-3 px-4 font-medium">{student.name}</td>
                          <td className="py-3 px-4 text-gray-600">{student.email}</td>
                          <td className="py-3 px-4">
                            <span className="px-2 py-1 bg-green-100 text-green-700 rounded-full text-sm">
                              {90 + Math.floor(Math.random() * 10)}%
                            </span>
                          </td>
                          <td className="py-3 px-4">
                            <span className="font-semibold text-blue-600">
                              {(3.5 + Math.random()).toFixed(1)}
                            </span>
                          </td>
                        </tr>
                      ))}
                    </tbody>
                  </table>
                </div>
              </CardContent>
            </Card>
          </>
        ) : (
          /* Credentials Tab */
          <>
            {/* Actions Bar */}
            <div className="flex justify-between items-center mb-6 print:hidden">
              <div>
                <h2 className="text-2xl font-bold text-gray-900">🔐 Kredencialet e Hyrjes</h2>
                <p className="text-gray-600">
                  Kredencialet për {students.length} nxënës dhe {parents.length} prindër
                </p>
              </div>
              <div className="flex gap-2">
                <Button variant="outline" onClick={() => setShowPasswords(!showPasswords)}>
                  {showPasswords ? <EyeOff className="w-4 h-4 mr-2" /> : <Eye className="w-4 h-4 mr-2" />}
                  {showPasswords ? 'Fshih' : 'Shfaq'} Passwords
                </Button>
                <Button variant="outline" onClick={exportToCSV}>
                  <Download className="w-4 h-4 mr-2" />
                  Shkarko CSV
                </Button>
                <Button onClick={handlePrint}>
                  <Printer className="w-4 h-4 mr-2" />
                  Printo
                </Button>
              </div>
            </div>

            {/* Print Header */}
            <div className="hidden print:block mb-6">
              <h1 className="text-2xl font-bold">Kredencialet e Hyrjes - Klasa 2A</h1>
              <p className="text-gray-600">Shkolla Fillore 'Skënderbeu' • {new Date().toLocaleDateString('sq-AL')}</p>
            </div>

            {/* Students Credentials */}
            <Card className="mb-6">
              <CardHeader className="bg-blue-50">
                <CardTitle className="flex items-center gap-2 text-blue-700">
                  <Users className="w-5 h-5" />
                  Nxënësit ({students.length})
                </CardTitle>
              </CardHeader>
              <CardContent className="p-0">
                <table className="w-full">
                  <thead>
                    <tr className="border-b bg-gray-50">
                      <th className="text-left py-3 px-4 font-semibold">Emri</th>
                      <th className="text-left py-3 px-4 font-semibold">Email</th>
                      <th className="text-left py-3 px-4 font-semibold">Password</th>
                      <th className="text-left py-3 px-4 font-semibold print:hidden">Veprime</th>
                    </tr>
                  </thead>
                  <tbody>
                    {students.map((student) => (
                      <tr key={student.id} className="border-b hover:bg-gray-50">
                        <td className="py-3 px-4 font-medium">{student.name}</td>
                        <td className="py-3 px-4 text-gray-600">{student.email}</td>
                        <td className="py-3 px-4 font-mono">
                          {showPasswords ? student.password : '••••••••'}
                        </td>
                        <td className="py-3 px-4 print:hidden">
                          <Button
                            size="sm"
                            variant="ghost"
                            onClick={() => copyToClipboard(`Email: ${student.email}\nPassword: ${student.password}`, student.id)}
                          >
                            {copiedId === student.id ? (
                              <Check className="w-4 h-4 text-green-500" />
                            ) : (
                              <Copy className="w-4 h-4" />
                            )}
                          </Button>
                        </td>
                      </tr>
                    ))}
                  </tbody>
                </table>
              </CardContent>
            </Card>

            {/* Parents Credentials */}
            <Card>
              <CardHeader className="bg-green-50">
                <CardTitle className="flex items-center gap-2 text-green-700">
                  <User className="w-5 h-5" />
                  Prindërit ({parents.length})
                </CardTitle>
              </CardHeader>
              <CardContent className="p-0">
                <table className="w-full">
                  <thead>
                    <tr className="border-b bg-gray-50">
                      <th className="text-left py-3 px-4 font-semibold">Emri</th>
                      <th className="text-left py-3 px-4 font-semibold">Fëmija</th>
                      <th className="text-left py-3 px-4 font-semibold">Email</th>
                      <th className="text-left py-3 px-4 font-semibold">Password</th>
                      <th className="text-left py-3 px-4 font-semibold print:hidden">Veprime</th>
                    </tr>
                  </thead>
                  <tbody>
                    {parents.map((parent) => (
                      <tr key={parent.id} className="border-b hover:bg-gray-50">
                        <td className="py-3 px-4 font-medium">{parent.name}</td>
                        <td className="py-3 px-4 text-gray-600">{parent.child}</td>
                        <td className="py-3 px-4 text-gray-600">{parent.email}</td>
                        <td className="py-3 px-4 font-mono">
                          {showPasswords ? parent.password : '••••••••'}
                        </td>
                        <td className="py-3 px-4 print:hidden">
                          <Button
                            size="sm"
                            variant="ghost"
                            onClick={() => copyToClipboard(`Email: ${parent.email}\nPassword: ${parent.password}`, parent.id)}
                          >
                            {copiedId === parent.id ? (
                              <Check className="w-4 h-4 text-green-500" />
                            ) : (
                              <Copy className="w-4 h-4" />
                            )}
                          </Button>
                        </td>
                      </tr>
                    ))}
                  </tbody>
                </table>
              </CardContent>
            </Card>

            {/* Direct Links Section */}
            <Card className="mt-6 print:hidden">
              <CardHeader className="bg-purple-50">
                <CardTitle className="flex items-center gap-2 text-purple-700">
                  🔗 Linqe Direkte për Demonstrim
                </CardTitle>
              </CardHeader>
              <CardContent className="p-6">
                <div className="space-y-4">
                  <div className="p-4 bg-blue-50 rounded-lg">
                    <p className="font-semibold text-blue-700 mb-2">📚 Paneli i Nxënësit (Luan Dervishi):</p>
                    <code className="text-sm break-all">
                      {window.location.origin}/student/dashboard?studentId=student-2a-11
                    </code>
                  </div>
                  <div className="p-4 bg-green-50 rounded-lg">
                    <p className="font-semibold text-green-700 mb-2">👨‍👩‍👧 Paneli i Prindit (Agron Hoxha):</p>
                    <code className="text-sm break-all">
                      {window.location.origin}/parent/dashboard?parentId=parent-aldi
                    </code>
                  </div>
                </div>
              </CardContent>
            </Card>
          </>
        )}
      </div>
    </div>
  );
}
