import React, { useState, useEffect } from 'react';
import { useNavigate } from 'react-router-dom';
import { toast } from 'sonner';

const BACKEND_URL = process.env.REACT_APP_BACKEND_URL || import.meta.env.REACT_APP_BACKEND_URL;

/**
 * Parent View of Child's Attendance & Grades
 * Prindërit mund të shohin mungesat dhe notat e fëmijës së tyre
 */
const ParentAttendanceGrades = () => {
  const navigate = useNavigate();
  
  const [view, setView] = useState('attendance'); // 'attendance' or 'grades'
  const [child, setChild] = useState(null);
  const [loading, setLoading] = useState(true);
  
  // Attendance data
  const [attendanceRecords, setAttendanceRecords] = useState([]);
  const [attendanceStats, setAttendanceStats] = useState({
    present: 0,
    absent: 0,
    late: 0,
    excused: 0,
    total: 0
  });
  
  // Grades data
  const [grades, setGrades] = useState([]);
  const [gradesBySubject, setGradesBySubject] = useState({});
  
  const parentId = localStorage.getItem('userId') || 'parent-demo-1';
  const childId = localStorage.getItem('childId') || 'demo-student-1';

  useEffect(() => {
    fetchChildInfo();
    fetchAttendance();
    fetchGrades();
  }, []);

  const fetchChildInfo = async () => {
    try {
      const response = await fetch(`${BACKEND_URL}/api/school/students/${childId}`);
      if (!response.ok) throw new Error('Failed to fetch child info');
      
      const data = await response.json();
      setChild(data);
    } catch (error) {
      console.error('Error fetching child info:', error);
    } finally {
      setLoading(false);
    }
  };

  const fetchAttendance = async () => {
    try {
      const response = await fetch(
        `${BACKEND_URL}/api/school/attendance?student_id=${childId}`
      );
      
      if (!response.ok) throw new Error('Failed to fetch attendance');
      
      const data = await response.json();
      setAttendanceRecords(data);
      
      // Calculate stats
      const stats = {
        present: data.filter(r => r.status === 'present').length,
        absent: data.filter(r => r.status === 'absent').length,
        late: data.filter(r => r.status === 'late').length,
        excused: data.filter(r => r.status === 'excused').length,
        total: data.length
      };
      setAttendanceStats(stats);
    } catch (error) {
      console.error('Error fetching attendance:', error);
      toast.error('Gabim në ngarkimin e mungësave');
    }
  };

  const fetchGrades = async () => {
    try {
      const response = await fetch(
        `${BACKEND_URL}/api/school/grades?student_id=${childId}`
      );
      
      if (!response.ok) throw new Error('Failed to fetch grades');
      
      const data = await response.json();
      setGrades(data);
      
      // Group by subject
      const bySubject = {};
      data.forEach(grade => {
        if (!bySubject[grade.subject_id]) {
          bySubject[grade.subject_id] = [];
        }
        bySubject[grade.subject_id].push(grade);
      });
      setGradesBySubject(bySubject);
    } catch (error) {
      console.error('Error fetching grades:', error);
      toast.error('Gabim në ngarkimin e notave');
    }
  };

  const getSubjectName = (subjectId) => {
    const names = {
      'math': 'Matematikë',
      'albanian': 'Gjuhë Shqipe',
      'science': 'Shkencë',
      'english': 'Anglisht',
      'history': 'Histori',
      'geography': 'Gjeografi'
    };
    return names[subjectId] || subjectId;
  };

  const calculateAverage = (subjectGrades) => {
    if (!subjectGrades || subjectGrades.length === 0) return 0;
    const sum = subjectGrades.reduce((acc, g) => acc + g.score, 0);
    return (sum / subjectGrades.length).toFixed(1);
  };

  if (loading) {
    return (
      <div className="min-h-screen flex items-center justify-center">
        <div className="text-center">
          <div className="animate-spin rounded-full h-16 w-16 border-b-4 border-blue-500 mx-auto"></div>
          <p className="mt-4 text-gray-600">Duke ngarkuar...</p>
        </div>
      </div>
    );
  }

  return (
    <div className="min-h-screen bg-gradient-to-br from-purple-50 to-pink-50 p-6">
      {/* Header */}
      <div className="max-w-7xl mx-auto mb-6">
        <button
          onClick={() => navigate('/parent-dashboard')}
          className="flex items-center text-gray-600 hover:text-gray-900 mb-4"
        >
          <svg className="w-6 h-6 mr-2" fill="none" stroke="currentColor" viewBox="0 0 24 24">
            <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M15 19l-7-7 7-7" />
          </svg>
          Prapa
        </button>
        
        <div className="flex items-center justify-between">
          <div>
            <h1 className="text-3xl font-bold text-gray-900">Mungesat dhe Notat</h1>
            {child && (
              <p className="text-gray-600 mt-1">Fëmija: {child.name} - Klasa {child.grade}</p>
            )}
          </div>
        </div>
      </div>

      {/* View Toggle */}
      <div className="max-w-7xl mx-auto mb-6">
        <div className="bg-white rounded-xl shadow-md p-2 inline-flex">
          <button
            onClick={() => setView('attendance')}
            className={`px-6 py-3 rounded-lg font-semibold transition-all ${
              view === 'attendance'
                ? 'bg-purple-500 text-white'
                : 'text-gray-600 hover:bg-gray-100'
            }`}
          >
            📋 Mungesat
          </button>
          <button
            onClick={() => setView('grades')}
            className={`px-6 py-3 rounded-lg font-semibold transition-all ${
              view === 'grades'
                ? 'bg-purple-500 text-white'
                : 'text-gray-600 hover:bg-gray-100'
            }`}
          >
            📊 Notat
          </button>
        </div>
      </div>

      {/* Content */}
      <div className="max-w-7xl mx-auto">
        {view === 'attendance' ? (
          <div className="space-y-6">
            {/* Stats Cards */}
            <div className="grid grid-cols-1 md:grid-cols-4 gap-4">
              <div className="bg-white rounded-xl shadow-md p-6">
                <div className="flex items-center justify-between">
                  <div>
                    <p className="text-sm text-gray-500">Prezent</p>
                    <p className="text-3xl font-bold text-green-600">{attendanceStats.present}</p>
                  </div>
                  <div className="w-12 h-12 bg-green-100 rounded-full flex items-center justify-center">
                    <span className="text-2xl">✓</span>
                  </div>
                </div>
              </div>
              
              <div className="bg-white rounded-xl shadow-md p-6">
                <div className="flex items-center justify-between">
                  <div>
                    <p className="text-sm text-gray-500">Mungon</p>
                    <p className="text-3xl font-bold text-red-600">{attendanceStats.absent}</p>
                  </div>
                  <div className="w-12 h-12 bg-red-100 rounded-full flex items-center justify-center">
                    <span className="text-2xl">✗</span>
                  </div>
                </div>
              </div>
              
              <div className="bg-white rounded-xl shadow-md p-6">
                <div className="flex items-center justify-between">
                  <div>
                    <p className="text-sm text-gray-500">Vonë</p>
                    <p className="text-3xl font-bold text-yellow-600">{attendanceStats.late}</p>
                  </div>
                  <div className="w-12 h-12 bg-yellow-100 rounded-full flex items-center justify-center">
                    <span className="text-2xl">⏰</span>
                  </div>
                </div>
              </div>
              
              <div className="bg-white rounded-xl shadow-md p-6">
                <div className="flex items-center justify-between">
                  <div>
                    <p className="text-sm text-gray-500">Përgjigjshmëria</p>
                    <p className="text-3xl font-bold text-blue-600">
                      {attendanceStats.total > 0
                        ? Math.round((attendanceStats.present / attendanceStats.total) * 100)
                        : 0}%
                    </p>
                  </div>
                  <div className="w-12 h-12 bg-blue-100 rounded-full flex items-center justify-center">
                    <span className="text-2xl">📊</span>
                  </div>
                </div>
              </div>
            </div>

            {/* Attendance History */}
            <div className="bg-white rounded-xl shadow-md overflow-hidden">
              <div className="p-6 border-b border-gray-200">
                <h2 className="text-xl font-bold text-gray-900">Historiku i Mungësave</h2>
              </div>
              
              <div className="overflow-x-auto">
                <table className="min-w-full divide-y divide-gray-200">
                  <thead className="bg-gray-50">
                    <tr>
                      <th className="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase">Data</th>
                      <th className="px-6 py-3 text-center text-xs font-medium text-gray-500 uppercase">Statusi</th>
                      <th className="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase">Shënime</th>
                    </tr>
                  </thead>
                  <tbody className="bg-white divide-y divide-gray-200">
                    {attendanceRecords.length === 0 ? (
                      <tr>
                        <td colSpan="3" className="px-6 py-8 text-center text-gray-500">
                          Nuk ka të dhëna për mungesat
                        </td>
                      </tr>
                    ) : (
                      attendanceRecords.map(record => (
                        <tr key={record.id} className="hover:bg-gray-50">
                          <td className="px-6 py-4 whitespace-nowrap text-sm text-gray-900">
                            {new Date(record.date).toLocaleDateString('sq-AL')}
                          </td>
                          <td className="px-6 py-4 whitespace-nowrap text-center">
                            <span className={`inline-block px-3 py-1 rounded-full text-sm font-semibold ${
                              record.status === 'present' ? 'bg-green-100 text-green-800' :
                              record.status === 'absent' ? 'bg-red-100 text-red-800' :
                              record.status === 'late' ? 'bg-yellow-100 text-yellow-800' :
                              'bg-blue-100 text-blue-800'
                            }`}>
                              {record.status === 'present' && '✓ Prezent'}
                              {record.status === 'absent' && '✗ Mungon'}
                              {record.status === 'late' && '⏰ Vonë'}
                              {record.status === 'excused' && '✓ Arsyetuar'}
                            </span>
                          </td>
                          <td className="px-6 py-4 text-sm text-gray-500">
                            {record.notes || '-'}
                          </td>
                        </tr>
                      ))
                    )}
                  </tbody>
                </table>
              </div>
            </div>
          </div>
        ) : (
          <div className="space-y-6">
            {/* Subject Cards */}
            {Object.keys(gradesBySubject).length === 0 ? (
              <div className="bg-white rounded-xl shadow-md p-12 text-center">
                <p className="text-gray-500">Nuk ka nota të regjistruara</p>
              </div>
            ) : (
              Object.entries(gradesBySubject).map(([subjectId, subjectGrades]) => (
                <div key={subjectId} className="bg-white rounded-xl shadow-md overflow-hidden">
                  <div className="bg-gradient-to-r from-purple-500 to-pink-500 p-6">
                    <div className="flex items-center justify-between text-white">
                      <h2 className="text-2xl font-bold">{getSubjectName(subjectId)}</h2>
                      <div className="text-right">
                        <p className="text-sm opacity-90">Mesatarja</p>
                        <p className="text-4xl font-bold">{calculateAverage(subjectGrades)}</p>
                      </div>
                    </div>
                  </div>
                  
                  <div className="p-6">
                    <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-4">
                      {subjectGrades.map(grade => (
                        <div key={grade.id} className="border-2 border-gray-200 rounded-lg p-4 hover:border-purple-300 transition-all">
                          <div className="flex items-start justify-between mb-2">
                            <div>
                              <p className="text-xs text-gray-500 uppercase">{grade.grade_type}</p>
                              <p className="text-sm text-gray-600">{new Date(grade.date).toLocaleDateString('sq-AL')}</p>
                            </div>
                            <div className="text-right">
                              <p className="text-3xl font-bold text-gray-900">{grade.score}</p>
                              <p className="text-sm text-gray-500">/{grade.max_score}</p>
                            </div>
                          </div>
                          {grade.notes && (
                            <p className="text-sm text-gray-600 mt-2 italic">"{grade.notes}"</p>
                          )}
                        </div>
                      ))}
                    </div>
                  </div>
                </div>
              ))
            )}
          </div>
        )}
      </div>
    </div>
  );
};

export default ParentAttendanceGrades;
