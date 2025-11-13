import React, { useState, useEffect } from 'react';
import { useNavigate } from 'react-router-dom';
import { toast } from 'sonner';
import { MessageCircle, BarChart3 } from 'lucide-react';

const BACKEND_URL = process.env.REACT_APP_BACKEND_URL || import.meta.env.REACT_APP_BACKEND_URL;

/**
 * Teacher Attendance & Grades Management
 * Mësuesit mund të shënojnë mungesat dhe notat e studentëve
 */
const TeacherAttendanceGrades = () => {
  const navigate = useNavigate();
  
  const [view, setView] = useState('attendance'); // 'attendance' or 'grades'
  const [classes, setClasses] = useState([]);
  const [selectedClass, setSelectedClass] = useState(null);
  const [students, setStudents] = useState([]);
  const [loading, setLoading] = useState(false);
  
  // Attendance state
  const [selectedDate, setSelectedDate] = useState(new Date().toISOString().split('T')[0]);
  const [attendanceRecords, setAttendanceRecords] = useState({});
  
  // Grades state
  const [selectedSubject, setSelectedSubject] = useState('math');
  const [gradeType, setGradeType] = useState('quiz'); // 'quiz', 'test', 'homework', 'participation'
  const [grades, setGrades] = useState({});
  
  const teacherId = localStorage.getItem('userId') || localStorage.getItem('teacherId') || 'teacher-demo-1';

  useEffect(() => {
    fetchClasses();
  }, []);

  useEffect(() => {
    if (selectedClass) {
      fetchStudents();
      if (view === 'attendance') {
        fetchAttendanceForDate();
      } else {
        fetchGrades();
      }
    }
  }, [selectedClass, selectedDate, view, selectedSubject]);

  const fetchClasses = async () => {
    try {
      console.log('Fetching classes for teacher:', teacherId);
      const response = await fetch(`${BACKEND_URL}/api/attendance-grades/classes?teacher_id=${teacherId}`);
      if (!response.ok) throw new Error('Failed to fetch classes');
      
      const data = await response.json();
      console.log('Classes loaded:', data);
      setClasses(data);
      
      if (data.length > 0) {
        setSelectedClass(data[0]);
      }
    } catch (error) {
      console.error('Error fetching classes:', error);
      toast.error('Gabim në ngarkimin e klasave');
    }
  };

  const fetchStudents = async () => {
    try {
      console.log('Fetching students for class:', selectedClass.id);
      const response = await fetch(`${BACKEND_URL}/api/attendance-grades/students?class_id=${selectedClass.id}`);
      if (!response.ok) throw new Error('Failed to fetch students');
      
      const data = await response.json();
      console.log('Students loaded:', data.length);
      setStudents(data);
    } catch (error) {
      console.error('Error fetching students:', error);
      toast.error('Gabim në ngarkimin e studentëve');
    }
  };

  const fetchAttendanceForDate = async () => {
    try {
      const response = await fetch(
        `${BACKEND_URL}/api/attendance-grades/attendance?class_id=${selectedClass.id}&date=${selectedDate}`
      );
      
      if (!response.ok) throw new Error('Failed to fetch attendance');
      
      const data = await response.json();
      
      // Convert array to object for easier lookup
      const recordsMap = {};
      data.forEach(record => {
        recordsMap[record.student_id] = record.status;
      });
      
      setAttendanceRecords(recordsMap);
    } catch (error) {
      console.error('Error fetching attendance:', error);
    }
  };

  const fetchGrades = async () => {
    try {
      const response = await fetch(
        `${BACKEND_URL}/api/attendance-grades/grades?class_id=${selectedClass.id}&subject_id=${selectedSubject}`
      );
      
      if (!response.ok) throw new Error('Failed to fetch grades');
      
      const data = await response.json();
      
      // Group by student
      const gradesMap = {};
      data.forEach(grade => {
        if (!gradesMap[grade.student_id]) {
          gradesMap[grade.student_id] = [];
        }
        gradesMap[grade.student_id].push(grade);
      });
      
      setGrades(gradesMap);
    } catch (error) {
      console.error('Error fetching grades:', error);
    }
  };

  const markAttendance = async (studentId, status) => {
    try {
      setAttendanceRecords({
        ...attendanceRecords,
        [studentId]: status
      });
      
      // teacher_id duhet të jetë query parameter, jo në body
      const response = await fetch(`${BACKEND_URL}/api/attendance-grades/attendance?teacher_id=${teacherId}`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({
          student_id: studentId,
          class_id: selectedClass.id,
          date: selectedDate,
          status: status
        })
      });
      
      if (!response.ok) {
        const errorText = await response.text();
        console.error('Attendance API error:', errorText);
        throw new Error('Failed to mark attendance');
      }
      
      toast.success(`Mungesa e shënuar: ${status}`);
    } catch (error) {
      console.error('Error marking attendance:', error);
      toast.error('Gabim në shënimin e mungësave');
    }
  };

  const addGrade = async (studentId, score, notes = '') => {
    try {
      // teacher_id duhet të jetë query parameter
      const response = await fetch(`${BACKEND_URL}/api/attendance-grades/grades?teacher_id=${teacherId}`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({
          student_id: studentId,
          class_id: selectedClass.id,
          subject_id: selectedSubject,
          grade_type: gradeType,
          grade_value: parseFloat(score),
          description: notes,
          date: new Date().toISOString().split('T')[0]
        })
      });
      
      if (!response.ok) {
        const errorText = await response.text();
        console.error('Grade API error:', errorText);
        throw new Error('Failed to add grade');
      }
      
      toast.success('Nota u shtua me sukses!');
      fetchGrades(); // Refresh
    } catch (error) {
      console.error('Error adding grade:', error);
      toast.error('Gabim në shtimin e notës');
    }
  };

  return (
    <div className="min-h-screen bg-gradient-to-br from-blue-50 to-indigo-50 p-6">
      {/* Header */}
      <div className="max-w-7xl mx-auto mb-6">
        <div className="flex items-center justify-between mb-4">
          <button
            onClick={() => navigate('/teacher-dashboard')}
            className="flex items-center text-gray-600 hover:text-gray-900"
          >
            <svg className="w-6 h-6 mr-2" fill="none" stroke="currentColor" viewBox="0 0 24 24">
              <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M15 19l-7-7 7-7" />
            </svg>
            Kthehu
          </button>
          
          <div className="flex gap-3">
            <button
              onClick={() => navigate('/teacher/messages')}
              className="flex items-center gap-2 px-4 py-2 bg-purple-600 hover:bg-purple-700 text-white rounded-lg font-semibold transition-all shadow-md"
            >
              <MessageCircle className="w-5 h-5" />
              Mesazhet
            </button>
            <button
              onClick={() => navigate('/teacher-dashboard')}
              className="flex items-center gap-2 px-4 py-2 bg-blue-600 hover:bg-blue-700 text-white rounded-lg font-semibold transition-all shadow-md"
            >
              <BarChart3 className="w-5 h-5" />
              Dashboard
            </button>
          </div>
        </div>
        
        <h1 className="text-3xl font-bold text-gray-900">Mungesat dhe Notat</h1>
      </div>

      {/* View Toggle */}
      <div className="max-w-7xl mx-auto mb-6">
        <div className="bg-white rounded-xl shadow-md p-2 inline-flex">
          <button
            onClick={() => setView('attendance')}
            className={`px-6 py-3 rounded-lg font-semibold transition-all ${
              view === 'attendance'
                ? 'bg-blue-500 text-white'
                : 'text-gray-600 hover:bg-gray-100'
            }`}
          >
            📋 Mungesat
          </button>
          <button
            onClick={() => setView('grades')}
            className={`px-6 py-3 rounded-lg font-semibold transition-all ${
              view === 'grades'
                ? 'bg-blue-500 text-white'
                : 'text-gray-600 hover:bg-gray-100'
            }`}
          >
            📊 Notat
          </button>
        </div>
      </div>

      {/* Filters */}
      <div className="max-w-7xl mx-auto mb-6">
        <div className="bg-white rounded-xl shadow-md p-4">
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
            
            {/* Date (for attendance) or Subject (for grades) */}
            {view === 'attendance' ? (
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
                  </select>
                </div>
                
                <div>
                  <label className="block text-sm font-medium text-gray-700 mb-2">
                    Lloji i Notës:
                  </label>
                  <select
                    value={gradeType}
                    onChange={(e) => setGradeType(e.target.value)}
                    className="w-full p-3 border-2 border-gray-300 rounded-lg focus:border-blue-500 focus:outline-none"
                  >
                    <option value="quiz">Kuiz</option>
                    <option value="test">Test</option>
                    <option value="homework">Detyrë</option>
                    <option value="participation">Pjesëmarrje</option>
                  </select>
                </div>
              </>
            )}
          </div>
        </div>
      </div>

      {/* Main Content */}
      <div className="max-w-7xl mx-auto">
        {students.length === 0 ? (
          <div className="bg-white rounded-xl shadow-md p-12 text-center">
            <p className="text-gray-500">Nuk ka studentë në këtë klasë</p>
          </div>
        ) : (
          <div className="bg-white rounded-xl shadow-md overflow-hidden">
            <table className="min-w-full divide-y divide-gray-200">
              <thead className="bg-gray-50">
                <tr>
                  <th className="px-6 py-4 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">
                    Studenti
                  </th>
                  {view === 'attendance' ? (
                    <th className="px-6 py-4 text-center text-xs font-medium text-gray-500 uppercase tracking-wider">
                      Statusi
                    </th>
                  ) : (
                    <>
                      <th className="px-6 py-4 text-center text-xs font-medium text-gray-500 uppercase tracking-wider">
                        Notat e Fundit
                      </th>
                      <th className="px-6 py-4 text-center text-xs font-medium text-gray-500 uppercase tracking-wider">
                        Mesatarja
                      </th>
                      <th className="px-6 py-4 text-center text-xs font-medium text-gray-500 uppercase tracking-wider">
                        Veprime
                      </th>
                    </>
                  )}
                </tr>
              </thead>
              <tbody className="bg-white divide-y divide-gray-200">
                {students.map(student => (
                  <tr key={student.id} className="hover:bg-gray-50">
                    <td className="px-6 py-4 whitespace-nowrap">
                      <div className="flex items-center">
                        <div className="flex-shrink-0 h-10 w-10 bg-blue-100 rounded-full flex items-center justify-center">
                          <span className="text-blue-600 font-semibold">
                            {student.first_name?.charAt(0) || student.email?.charAt(0) || '?'}
                          </span>
                        </div>
                        <div className="ml-4">
                          <div className="text-sm font-medium text-gray-900">
                            {student.first_name} {student.last_name}
                          </div>
                        </div>
                      </div>
                    </td>
                    
                    {view === 'attendance' ? (
                      <td className="px-6 py-4 whitespace-nowrap text-center">
                        <div className="flex justify-center gap-2">
                          {['present', 'absent', 'late', 'excused'].map(status => (
                            <button
                              key={status}
                              onClick={() => markAttendance(student.id, status)}
                              className={`px-4 py-2 rounded-lg text-sm font-semibold transition-all ${
                                attendanceRecords[student.id] === status
                                  ? status === 'present' ? 'bg-green-500 text-white' :
                                    status === 'absent' ? 'bg-red-500 text-white' :
                                    status === 'late' ? 'bg-yellow-500 text-white' :
                                    'bg-blue-500 text-white'
                                  : 'bg-gray-100 text-gray-600 hover:bg-gray-200'
                              }`}
                            >
                              {status === 'present' && '✓ Prezent'}
                              {status === 'absent' && '✗ Mungon'}
                              {status === 'late' && '⏰ Vonë'}
                              {status === 'excused' && '✓ Arsyetuar'}
                            </button>
                          ))}
                        </div>
                      </td>
                    ) : (
                      <>
                        <td className="px-6 py-4 text-center">
                          <div className="flex justify-center gap-2">
                            {grades[student.id]?.slice(0, 3).map((grade, idx) => (
                              <span
                                key={idx}
                                className="inline-block px-3 py-1 bg-blue-100 text-blue-800 rounded-full text-sm font-semibold"
                              >
                                {grade.score}/{grade.max_score}
                              </span>
                            )) || <span className="text-gray-400">-</span>}
                          </div>
                        </td>
                        <td className="px-6 py-4 text-center">
                          <span className="text-lg font-bold text-gray-900">
                            {grades[student.id]
                              ? (grades[student.id].reduce((sum, g) => sum + g.score, 0) / grades[student.id].length).toFixed(1)
                              : '-'}
                          </span>
                        </td>
                        <td className="px-6 py-4 text-center">
                          <button
                            onClick={() => {
                              const score = prompt('Shëno notën (0-100):');
                              if (score !== null && !isNaN(score)) {
                                const notes = prompt('Shënime (opsionale):') || '';
                                addGrade(student.id, score, notes);
                              }
                            }}
                            className="px-4 py-2 bg-blue-500 text-white rounded-lg hover:bg-blue-600 transition-all"
                          >
                            + Shto Notë
                          </button>
                        </td>
                      </>
                    )}
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
        )}
      </div>
    </div>
  );
};

export default TeacherAttendanceGrades;
