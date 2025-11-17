import { useState, useEffect } from "react";
import { useNavigate, useSearchParams } from "react-router-dom";
import { Card, CardContent } from "../components/ui/card";
import { Button } from "../components/ui/button";
import { ArrowLeft, Calendar, BookOpen, Users, CheckCircle, XCircle, Clock, AlertCircle } from "lucide-react";
import { toast } from "sonner";

const BACKEND_URL = process.env.REACT_APP_BACKEND_URL || "https://learning-platform-23.preview.emergentagent.com";

export default function TeacherGradesAttendance() {
  const navigate = useNavigate();
  const [searchParams] = useSearchParams();
  const teacherId = searchParams.get('teacherId') || 'teacher-demo-1';
  
  const [activeTab, setActiveTab] = useState('attendance'); // 'attendance' or 'grades'
  const [classes, setClasses] = useState([]);
  const [selectedClass, setSelectedClass] = useState(null);
  const [students, setStudents] = useState([]);
  const [loading, setLoading] = useState(true);
  
  // Attendance
  const [selectedDate, setSelectedDate] = useState(new Date().toISOString().split('T')[0]);
  const [attendanceData, setAttendanceData] = useState({});
  
  // Grades
  const [selectedSubject, setSelectedSubject] = useState('math');
  const [selectedSemester, setSelectedSemester] = useState(1);
  const [gradesData, setGradesData] = useState({});
  const [showGradeModal, setShowGradeModal] = useState(false);
  const [gradeModalData, setGradeModalData] = useState(null);

  useEffect(() => {
    loadClasses();
  }, []);

  useEffect(() => {
    if (selectedClass) {
      loadStudents();
      if (activeTab === 'attendance') {
        loadAttendance();
      } else {
        loadGrades();
      }
    }
  }, [selectedClass, selectedDate, activeTab, selectedSubject, selectedSemester]);

  const loadClasses = async () => {
    try {
      const res = await fetch(`${BACKEND_URL}/api/school/classes?teacher_id=${teacherId}`);
      if (res.ok) {
        const data = await res.json();
        setClasses(data);
        if (data.length > 0) setSelectedClass(data[0]);
      }
    } catch (error) {
      console.error("Error loading classes:", error);
      toast.error("Gabim në ngarkimin e klasave");
    }
    setLoading(false);
  };

  const loadStudents = async () => {
    try {
      const res = await fetch(`${BACKEND_URL}/api/school/students?class_id=${selectedClass.id}`);
      if (res.ok) {
        const data = await res.json();
        setStudents(data);
      }
    } catch (error) {
      console.error("Error loading students:", error);
    }
  };

  const loadAttendance = async () => {
    try {
      const res = await fetch(
        `${BACKEND_URL}/api/school/attendance?class_id=${selectedClass.id}&date=${selectedDate}`
      );
      if (res.ok) {
        const data = await res.json();
        const attendanceMap = {};
        data.forEach(record => {
          attendanceMap[record.student_id] = record.status;
        });
        setAttendanceData(attendanceMap);
      }
    } catch (error) {
      console.error("Error loading attendance:", error);
    }
  };

  const markAttendance = async (studentId, status) => {
    try {
      const res = await fetch(`${BACKEND_URL}/api/school/attendance`, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({
          student_id: studentId,
          class_id: selectedClass.id,
          date: selectedDate,
          status: status,
          marked_by: teacherId
        })
      });

      if (res.ok) {
        setAttendanceData(prev => ({ ...prev, [studentId]: status }));
        const statusText = {
          present: 'Prezent',
          absent: 'Mungon',
          late: 'Vonë',
          excused: 'Arsyetuar'
        }[status];
        toast.success(`✓ Shënuar: ${statusText}`);
      } else {
        toast.error("Gabim në shënimin e mungesës");
      }
    } catch (error) {
      console.error("Error marking attendance:", error);
      toast.error("Gabim në shënimin e mungesës");
    }
  };

  const loadGrades = async () => {
    try {
      const res = await fetch(
        `${BACKEND_URL}/api/school/grades?class_id=${selectedClass.id}&subject_id=${selectedSubject}&semester=${selectedSemester}`
      );
      if (res.ok) {
        const data = await res.json();
        const gradesMap = {};
        data.forEach(grade => {
          if (!gradesMap[grade.student_id]) {
            gradesMap[grade.student_id] = [];
          }
          gradesMap[grade.student_id].push(grade);
        });
        setGradesData(gradesMap);
      }
    } catch (error) {
      console.error("Error loading grades:", error);
    }
  };

  const openGradeModal = (student) => {
    setGradeModalData({
      student: student,
      grade_value: 3,
      grade_type: 'quiz',
      description: '',
      notes: ''
    });
    setShowGradeModal(true);
  };

  const submitGrade = async () => {
    if (!gradeModalData) return;

    try {
      const res = await fetch(`${BACKEND_URL}/api/school/grades`, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({
          student_id: gradeModalData.student.id,
          class_id: selectedClass.id,
          teacher_id: teacherId,
          subject_id: selectedSubject,
          grade_value: parseInt(gradeModalData.grade_value),
          grade_type: gradeModalData.grade_type,
          description: gradeModalData.description,
          date: new Date().toISOString().split('T')[0],
          semester: selectedSemester,
          notes: gradeModalData.notes
        })
      });

      if (res.ok) {
        toast.success("✓ Nota u shtua me sukses!");
        setShowGradeModal(false);
        setGradeModalData(null);
        loadGrades();
      } else {
        const error = await res.json();
        toast.error(error.detail || "Gabim në shtimin e notës");
      }
    } catch (error) {
      console.error("Error submitting grade:", error);
      toast.error("Gabim në shtimin e notës");
    }
  };

  const getAverageGrade = (studentId) => {
    const grades = gradesData[studentId] || [];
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

  if (loading) {
    return (
      <div className="min-h-screen bg-gradient-to-b from-blue-50 to-purple-50 flex items-center justify-center">
        <div className="text-2xl">Duke ngarkuar...</div>
      </div>
    );
  }

  return (
    <div className="min-h-screen bg-gradient-to-b from-blue-50 to-purple-50">
      {/* Header */}
      <div className="bg-white shadow-md sticky top-0 z-10">
        <div className="max-w-7xl mx-auto px-4 py-4">
          <div className="flex items-center justify-between">
            <button
              onClick={() => navigate(-1)}
              className="flex items-center text-gray-600 hover:text-gray-900"
            >
              <ArrowLeft className="w-5 h-5 mr-2" />
              Kthehu
            </button>
            
            <h1 className="text-2xl font-bold text-gray-900">
              👨‍🏫 Mungesat & Notat
            </h1>

            <div className="w-24"></div>
          </div>
        </div>
      </div>

      <div className="max-w-7xl mx-auto px-4 py-6">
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

        {/* Filters */}
        <Card className="mb-6">
          <CardContent className="p-4">
            <div className="grid grid-cols-1 md:grid-cols-3 gap-4">
              {/* Class Selection */}
              <div>
                <label className="block text-sm font-medium text-gray-700 mb-2">
                  Klasa:
                </label>
                <select
                  value={selectedClass?.id || ''}
                  onChange={(e) => {
                    const cls = classes.find(c => c.id === e.target.value);
                    setSelectedClass(cls);
                  }}
                  className="w-full p-3 border-2 border-gray-300 rounded-lg focus:border-blue-500 focus:outline-none"
                >
                  {classes.map(cls => (
                    <option key={cls.id} value={cls.id}>
                      Klasa {cls.grade}{cls.section}
                    </option>
                  ))}
                </select>
              </div>
              
              {activeTab === 'attendance' ? (
                <div>
                  <label className="block text-sm font-medium text-gray-700 mb-2">
                    Data:
                  </label>
                  <input
                    type="date"
                    value={selectedDate}
                    onChange={(e) => setSelectedDate(e.target.value)}
                    className="w-full p-3 border-2 border-gray-300 rounded-lg focus:border-blue-500 focus:outline-none"
                  />
                </div>
              ) : (
                <>
                  <div>
                    <label className="block text-sm font-medium text-gray-700 mb-2">
                      Lënda:
                    </label>
                    <select
                      value={selectedSubject}
                      onChange={(e) => setSelectedSubject(e.target.value)}
                      className="w-full p-3 border-2 border-gray-300 rounded-lg focus:border-blue-500 focus:outline-none"
                    >
                      <option value="math">Matematikë</option>
                      <option value="albanian">Gjuhë Shqipe</option>
                      <option value="science">Shkencë</option>
                      <option value="english">Anglisht</option>
                      <option value="history">Histori</option>
                      <option value="geography">Gjeografi</option>
                    </select>
                  </div>
                  
                  <div>
                    <label className="block text-sm font-medium text-gray-700 mb-2">
                      Semestri:
                    </label>
                    <select
                      value={selectedSemester}
                      onChange={(e) => setSelectedSemester(parseInt(e.target.value))}
                      className="w-full p-3 border-2 border-gray-300 rounded-lg focus:border-blue-500 focus:outline-none"
                    >
                      <option value="1">Semestri 1</option>
                      <option value="2">Semestri 2</option>
                    </select>
                  </div>
                </>
              )}
            </div>
          </CardContent>
        </Card>

        {/* Students Table */}
        <Card>
          <CardContent className="p-0">
            <div className="overflow-x-auto">
              <table className="w-full">
                <thead className="bg-gray-50">
                  <tr>
                    <th className="px-6 py-4 text-left text-sm font-semibold text-gray-700">
                      Nr.
                    </th>
                    <th className="px-6 py-4 text-left text-sm font-semibold text-gray-700">
                      Emri i Nxënësit
                    </th>
                    {activeTab === 'attendance' ? (
                      <th className="px-6 py-4 text-center text-sm font-semibold text-gray-700">
                        Statusi
                      </th>
                    ) : (
                      <>
                        <th className="px-6 py-4 text-center text-sm font-semibold text-gray-700">
                          Notat
                        </th>
                        <th className="px-6 py-4 text-center text-sm font-semibold text-gray-700">
                          Mesatarja
                        </th>
                        <th className="px-6 py-4 text-center text-sm font-semibold text-gray-700">
                          Veprime
                        </th>
                      </>
                    )}
                  </tr>
                </thead>
                <tbody className="divide-y divide-gray-200">
                  {students.length === 0 ? (
                    <tr>
                      <td colSpan={activeTab === 'attendance' ? 3 : 5} className="px-6 py-8 text-center text-gray-500">
                        <Users className="w-12 h-12 mx-auto mb-2 text-gray-400" />
                        Nuk ka nxënës në këtë klasë
                      </td>
                    </tr>
                  ) : (
                    students.map((student, idx) => (
                      <tr key={student.id} className="hover:bg-gray-50">
                        <td className="px-6 py-4 text-sm text-gray-900">
                          {idx + 1}
                        </td>
                        <td className="px-6 py-4">
                          <div className="flex items-center gap-3">
                            <div className="w-10 h-10 bg-gradient-to-br from-blue-400 to-purple-400 rounded-full flex items-center justify-center text-white font-bold">
                              {student.first_name[0]}{student.last_name[0]}
                            </div>
                            <div>
                              <div className="font-semibold text-gray-900">
                                {student.first_name} {student.last_name}
                              </div>
                              <div className="text-sm text-gray-500">
                                {student.email}
                              </div>
                            </div>
                          </div>
                        </td>
                        
                        {activeTab === 'attendance' ? (
                          <td className="px-6 py-4">
                            <div className="flex justify-center gap-2">
                              <button
                                onClick={() => markAttendance(student.id, 'present')}
                                className={`px-4 py-2 rounded-lg text-sm font-semibold transition-all flex items-center gap-1 ${
                                  attendanceData[student.id] === 'present'
                                    ? 'bg-green-500 text-white'
                                    : 'bg-gray-100 text-gray-600 hover:bg-gray-200'
                                }`}
                              >
                                <CheckCircle className="w-4 h-4" />
                                Prezent
                              </button>
                              <button
                                onClick={() => markAttendance(student.id, 'absent')}
                                className={`px-4 py-2 rounded-lg text-sm font-semibold transition-all flex items-center gap-1 ${
                                  attendanceData[student.id] === 'absent'
                                    ? 'bg-red-500 text-white'
                                    : 'bg-gray-100 text-gray-600 hover:bg-gray-200'
                                }`}
                              >
                                <XCircle className="w-4 h-4" />
                                Mungon
                              </button>
                              <button
                                onClick={() => markAttendance(student.id, 'late')}
                                className={`px-4 py-2 rounded-lg text-sm font-semibold transition-all flex items-center gap-1 ${
                                  attendanceData[student.id] === 'late'
                                    ? 'bg-yellow-500 text-white'
                                    : 'bg-gray-100 text-gray-600 hover:bg-gray-200'
                                }`}
                              >
                                <Clock className="w-4 h-4" />
                                Vonë
                              </button>
                              <button
                                onClick={() => markAttendance(student.id, 'excused')}
                                className={`px-4 py-2 rounded-lg text-sm font-semibold transition-all flex items-center gap-1 ${
                                  attendanceData[student.id] === 'excused'
                                    ? 'bg-blue-500 text-white'
                                    : 'bg-gray-100 text-gray-600 hover:bg-gray-200'
                                }`}
                              >
                                <AlertCircle className="w-4 h-4" />
                                Arsyetuar
                              </button>
                            </div>
                          </td>
                        ) : (
                          <>
                            <td className="px-6 py-4">
                              <div className="flex justify-center gap-2 flex-wrap">
                                {(gradesData[student.id] || []).slice(0, 5).map((grade, gIdx) => (
                                  <span
                                    key={gIdx}
                                    className={`px-3 py-1 rounded-full text-sm font-semibold ${getGradeColor(grade.grade_value)}`}
                                    title={`${grade.grade_type}: ${grade.description || ''}`}
                                  >
                                    {grade.grade_value}/5
                                  </span>
                                ))}
                                {(!gradesData[student.id] || gradesData[student.id].length === 0) && (
                                  <span className="text-gray-400">Nuk ka nota</span>
                                )}
                              </div>
                            </td>
                            <td className="px-6 py-4 text-center">
                              <span className="text-lg font-bold text-gray-900">
                                {getAverageGrade(student.id)}
                              </span>
                            </td>
                            <td className="px-6 py-4 text-center">
                              <Button
                                onClick={() => openGradeModal(student)}
                                className="bg-blue-500 hover:bg-blue-600"
                              >
                                + Shto Notë
                              </Button>
                            </td>
                          </>
                        )}
                      </tr>
                    ))
                  )}
                </tbody>
              </table>
            </div>
          </CardContent>
        </Card>
      </div>

      {/* Grade Modal */}
      {showGradeModal && gradeModalData && (
        <div className="fixed inset-0 bg-black bg-opacity-50 flex items-center justify-center z-50">
          <div className="bg-white rounded-xl shadow-2xl p-6 max-w-md w-full mx-4">
            <h3 className="text-2xl font-bold mb-4">
              Shto Notë për {gradeModalData.student.first_name} {gradeModalData.student.last_name}
            </h3>
            
            <div className="space-y-4">
              {/* Grade Value (1-5) */}
              <div>
                <label className="block text-sm font-medium text-gray-700 mb-2">
                  Nota (1-5):
                </label>
                <div className="flex gap-2 justify-center">
                  {[1, 2, 3, 4, 5].map(value => (
                    <button
                      key={value}
                      onClick={() => setGradeModalData({ ...gradeModalData, grade_value: value })}
                      className={`w-14 h-14 rounded-full font-bold text-xl transition-all ${
                        gradeModalData.grade_value === value
                          ? value >= 4 ? 'bg-green-500 text-white' :
                            value >= 3 ? 'bg-blue-500 text-white' :
                            value >= 2 ? 'bg-yellow-500 text-white' :
                            'bg-red-500 text-white'
                          : 'bg-gray-100 text-gray-600 hover:bg-gray-200'
                      }`}
                    >
                      {value}
                    </button>
                  ))}
                </div>
              </div>

              {/* Grade Type */}
              <div>
                <label className="block text-sm font-medium text-gray-700 mb-2">
                  Lloji i Notës:
                </label>
                <select
                  value={gradeModalData.grade_type}
                  onChange={(e) => setGradeModalData({ ...gradeModalData, grade_type: e.target.value })}
                  className="w-full p-3 border-2 border-gray-300 rounded-lg focus:border-blue-500 focus:outline-none"
                >
                  <option value="quiz">Kuiz</option>
                  <option value="test">Test</option>
                  <option value="homework">Detyrë Shtëpie</option>
                  <option value="participation">Pjesëmarrje</option>
                  <option value="midterm">Provim Gjysmëvjetor</option>
                  <option value="final">Provim Final</option>
                </select>
              </div>

              {/* Description */}
              <div>
                <label className="block text-sm font-medium text-gray-700 mb-2">
                  Përshkrimi:
                </label>
                <input
                  type="text"
                  value={gradeModalData.description}
                  onChange={(e) => setGradeModalData({ ...gradeModalData, description: e.target.value })}
                  placeholder="p.sh. Kuizi i parë - Thyesat"
                  className="w-full p-3 border-2 border-gray-300 rounded-lg focus:border-blue-500 focus:outline-none"
                />
              </div>

              {/* Notes */}
              <div>
                <label className="block text-sm font-medium text-gray-700 mb-2">
                  Shënime (opsionale):
                </label>
                <textarea
                  value={gradeModalData.notes}
                  onChange={(e) => setGradeModalData({ ...gradeModalData, notes: e.target.value })}
                  placeholder="Shënime shtesë..."
                  rows="3"
                  className="w-full p-3 border-2 border-gray-300 rounded-lg focus:border-blue-500 focus:outline-none"
                />
              </div>
            </div>

            <div className="flex gap-3 mt-6">
              <Button
                onClick={() => {
                  setShowGradeModal(false);
                  setGradeModalData(null);
                }}
                className="flex-1 bg-gray-300 hover:bg-gray-400 text-gray-800"
              >
                Anulo
              </Button>
              <Button
                onClick={submitGrade}
                className="flex-1 bg-blue-500 hover:bg-blue-600"
              >
                Ruaj Notën
              </Button>
            </div>
          </div>
        </div>
      )}
    </div>
  );
}
