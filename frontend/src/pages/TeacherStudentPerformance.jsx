import React, { useState, useEffect } from 'react';
import { useNavigate } from 'react-router-dom';
import { toast } from 'sonner';

const BACKEND_URL = process.env.REACT_APP_BACKEND_URL || import.meta.env.REACT_APP_BACKEND_URL;

/**
 * Teacher Dashboard - Student Performance Analytics
 * Mësuesit mund të shohin performancën e detajuar të çdo studenti
 */
const TeacherStudentPerformance = () => {
  const navigate = useNavigate();
  
  const [classes, setClasses] = useState([]);
  const [selectedClass, setSelectedClass] = useState(null);
  const [students, setStudents] = useState([]);
  const [selectedStudent, setSelectedStudent] = useState(null);
  const [analytics, setAnalytics] = useState(null);
  const [loading, setLoading] = useState(false);
  
  const teacherId = localStorage.getItem('userId') || 'teacher-demo-1';

  useEffect(() => {
    fetchClasses();
  }, []);

  useEffect(() => {
    if (selectedClass) {
      fetchStudents();
    }
  }, [selectedClass]);

  useEffect(() => {
    if (selectedStudent) {
      fetchStudentAnalytics();
    }
  }, [selectedStudent]);

  const fetchClasses = async () => {
    try {
      const response = await fetch(`${BACKEND_URL}/api/school/classes?teacher_id=${teacherId}`);
      if (!response.ok) throw new Error('Failed to fetch classes');
      
      const data = await response.json();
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
      const response = await fetch(`${BACKEND_URL}/api/school/students?class_id=${selectedClass.id}`);
      if (!response.ok) throw new Error('Failed to fetch students');
      
      const data = await response.json();
      setStudents(data);
      
      if (data.length > 0) {
        setSelectedStudent(data[0]);
      }
    } catch (error) {
      console.error('Error fetching students:', error);
      toast.error('Gabim në ngarkimin e studentëve');
    }
  };

  const fetchStudentAnalytics = async () => {
    try {
      setLoading(true);
      const response = await fetch(
        `${BACKEND_URL}/api/school/enhanced-lessons/analytics/performance/${selectedStudent.id}`
      );
      
      if (!response.ok) {
        // If no analytics available, create empty state
        setAnalytics({
          student_id: selectedStudent.id,
          student_name: selectedStudent.name,
          total_lessons_completed: 0,
          total_questions_answered: 0,
          overall_accuracy: 0,
          subject_performance: {},
          strong_topics: [],
          weak_topics: [],
          recent_lessons: []
        });
        return;
      }
      
      const data = await response.json();
      setAnalytics(data);
    } catch (error) {
      console.error('Error fetching analytics:', error);
      // Create empty state on error
      setAnalytics({
        student_id: selectedStudent.id,
        student_name: selectedStudent.name,
        total_lessons_completed: 0,
        total_questions_answered: 0,
        overall_accuracy: 0,
        subject_performance: {},
        strong_topics: [],
        weak_topics: [],
        recent_lessons: []
      });
    } finally {
      setLoading(false);
    }
  };

  const getSubjectName = (subjectId) => {
    const names = {
      'math': 'Matematikë',
      'albanian': 'Gjuhë Shqipe',
      'science': 'Shkencë',
      'english': 'Anglisht'
    };
    return names[subjectId] || subjectId;
  };

  return (
    <div className="min-h-screen bg-gradient-to-br from-blue-50 to-indigo-50 p-6">
      {/* Header */}
      <div className="max-w-7xl mx-auto mb-6">
        <button
          onClick={() => navigate('/teacher-dashboard')}
          className="flex items-center text-gray-600 hover:text-gray-900 mb-4"
        >
          <svg className="w-6 h-6 mr-2" fill="none" stroke="currentColor" viewBox="0 0 24 24">
            <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M15 19l-7-7 7-7" />
          </svg>
          Prapa
        </button>
        
        <h1 className="text-3xl font-bold text-gray-900">Performanca e Studentëve</h1>
      </div>

      {/* Filters */}
      <div className="max-w-7xl mx-auto mb-6">
        <div className="bg-white rounded-xl shadow-md p-4">
          <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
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
            
            {/* Student Selection */}
            <div>
              <label className="block text-sm font-medium text-gray-700 mb-2">
                Studenti:
              </label>
              <select
                value={selectedStudent?.id || ''}
                onChange={(e) => {
                  const student = students.find(s => s.id === e.target.value);
                  setSelectedStudent(student);
                }}
                className="w-full p-3 border-2 border-gray-300 rounded-lg focus:border-blue-500 focus:outline-none"
              >
                {students.map(student => (
                  <option key={student.id} value={student.id}>
                    {student.name}
                  </option>
                ))}
              </select>
            </div>
          </div>
        </div>
      </div>

      {/* Analytics Content */}
      {loading ? (
        <div className="max-w-7xl mx-auto">
          <div className="bg-white rounded-xl shadow-md p-12 text-center">
            <div className="animate-spin rounded-full h-16 w-16 border-b-4 border-blue-500 mx-auto"></div>
            <p className="mt-4 text-gray-600">Duke ngarkuar të dhënat...</p>
          </div>
        </div>
      ) : analytics ? (
        <div className="max-w-7xl mx-auto space-y-6">
          {/* Overview Stats */}
          <div className="grid grid-cols-1 md:grid-cols-4 gap-4">
            <div className="bg-white rounded-xl shadow-md p-6">
              <p className="text-sm text-gray-500 mb-2">Mësime të Përfunduara</p>
              <p className="text-4xl font-bold text-blue-600">{analytics.total_lessons_completed}</p>
            </div>
            
            <div className="bg-white rounded-xl shadow-md p-6">
              <p className="text-sm text-gray-500 mb-2">Pyetje të Përgjigjura</p>
              <p className="text-4xl font-bold text-green-600">{analytics.total_questions_answered}</p>
            </div>
            
            <div className="bg-white rounded-xl shadow-md p-6">
              <p className="text-sm text-gray-500 mb-2">Saktësia e Përgjithshme</p>
              <p className="text-4xl font-bold text-purple-600">{analytics.overall_accuracy.toFixed(1)}%</p>
            </div>
            
            <div className="bg-white rounded-xl shadow-md p-6">
              <p className="text-sm text-gray-500 mb-2">Aktiviteti i Fundit</p>
              <p className="text-lg font-semibold text-gray-700">
                {analytics.last_activity_date
                  ? new Date(analytics.last_activity_date).toLocaleDateString('sq-AL')
                  : 'Asnjë'}
              </p>
            </div>
          </div>

          {/* Subject Performance */}
          <div className="bg-white rounded-xl shadow-md overflow-hidden">
            <div className="p-6 border-b border-gray-200">
              <h2 className="text-xl font-bold text-gray-900">Performanca sipas Lëndës</h2>
            </div>
            
            <div className="p-6">
              {Object.keys(analytics.subject_performance).length === 0 ? (
                <p className="text-center text-gray-500 py-8">Nuk ka të dhëna të disponueshme</p>
              ) : (
                <div className="space-y-4">
                  {Object.entries(analytics.subject_performance).map(([subjectId, performance]) => (
                    <div key={subjectId} className="border-2 border-gray-200 rounded-lg p-4">
                      <div className="flex items-center justify-between mb-3">
                        <h3 className="text-lg font-semibold text-gray-900">
                          {getSubjectName(subjectId)}
                        </h3>
                        <span className="text-2xl font-bold text-blue-600">
                          {performance.accuracy.toFixed(1)}%
                        </span>
                      </div>
                      
                      <div className="grid grid-cols-3 gap-4 text-center">
                        <div>
                          <p className="text-sm text-gray-500">Mësime</p>
                          <p className="text-xl font-semibold text-gray-900">{performance.lessons_done}</p>
                        </div>
                        <div>
                          <p className="text-sm text-gray-500">Pyetje</p>
                          <p className="text-xl font-semibold text-gray-900">{performance.total_questions}</p>
                        </div>
                        <div>
                          <p className="text-sm text-gray-500">Koha (min)</p>
                          <p className="text-xl font-semibold text-gray-900">
                            {Math.round(performance.time_spent / 60)}
                          </p>
                        </div>
                      </div>
                      
                      {/* Progress Bar */}
                      <div className="mt-4">
                        <div className="w-full bg-gray-200 rounded-full h-3">
                          <div
                            className="bg-gradient-to-r from-blue-500 to-purple-500 h-3 rounded-full transition-all"
                            style={{ width: `${performance.accuracy}%` }}
                          ></div>
                        </div>
                      </div>
                    </div>
                  ))}
                </div>
              )}
            </div>
          </div>

          {/* Strengths and Weaknesses */}
          <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
            {/* Strengths */}
            <div className="bg-white rounded-xl shadow-md p-6">
              <h2 className="text-xl font-bold text-green-600 mb-4">💪 Pikat e Forta</h2>
              {analytics.strong_topics.length === 0 ? (
                <p className="text-gray-500 text-center py-4">Asnjë e dhënë akoma</p>
              ) : (
                <ul className="space-y-2">
                  {analytics.strong_topics.map((topic, index) => (
                    <li key={index} className="flex items-center p-3 bg-green-50 rounded-lg">
                      <span className="text-green-600 mr-3">✓</span>
                      <span className="text-gray-900">{getSubjectName(topic)}</span>
                    </li>
                  ))}
                </ul>
              )}
            </div>
            
            {/* Weaknesses */}
            <div className="bg-white rounded-xl shadow-md p-6">
              <h2 className="text-xl font-bold text-orange-600 mb-4">🎯 Fusha për Përmirësim</h2>
              {analytics.weak_topics.length === 0 ? (
                <p className="text-gray-500 text-center py-4">Asnjë e dhënë akoma</p>
              ) : (
                <ul className="space-y-2">
                  {analytics.weak_topics.map((topic, index) => (
                    <li key={index} className="flex items-center p-3 bg-orange-50 rounded-lg">
                      <span className="text-orange-600 mr-3">!</span>
                      <span className="text-gray-900">{getSubjectName(topic)}</span>
                    </li>
                  ))}
                </ul>
              )}
            </div>
          </div>

          {/* Recent Activity */}
          <div className="bg-white rounded-xl shadow-md overflow-hidden">
            <div className="p-6 border-b border-gray-200">
              <h2 className="text-xl font-bold text-gray-900">Aktiviteti i Fundit</h2>
            </div>
            
            <div className="p-6">
              {analytics.recent_lessons.length === 0 ? (
                <p className="text-center text-gray-500 py-8">Asnjë aktivitet i fundit</p>
              ) : (
                <div className="space-y-3">
                  {analytics.recent_lessons.map((lesson, index) => (
                    <div key={index} className="flex items-center justify-between p-4 border-2 border-gray-200 rounded-lg hover:border-blue-300 transition-all">
                      <div className="flex-1">
                        <h3 className="font-semibold text-gray-900">{lesson.lesson_title}</h3>
                        <p className="text-sm text-gray-500">
                          {lesson.date ? new Date(lesson.date).toLocaleDateString('sq-AL') : '-'}
                        </p>
                      </div>
                      
                      <div className="flex items-center gap-4">
                        <div className="text-right">
                          <p className="text-sm text-gray-500">Saktësia</p>
                          <p className="text-lg font-bold text-blue-600">
                            {lesson.accuracy ? lesson.accuracy.toFixed(1) : 0}%
                          </p>
                        </div>
                        
                        {lesson.completed ? (
                          <span className="px-3 py-1 bg-green-100 text-green-800 rounded-full text-sm font-semibold">
                            ✓ Përfunduar
                          </span>
                        ) : (
                          <span className="px-3 py-1 bg-yellow-100 text-yellow-800 rounded-full text-sm font-semibold">
                            ⏳ Në Progres
                          </span>
                        )}
                      </div>
                    </div>
                  ))}
                </div>
              )}
            </div>
          </div>
        </div>
      ) : null}
    </div>
  );
};

export default TeacherStudentPerformance;
