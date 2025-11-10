import React, { useState, useEffect } from 'react';
import { useNavigate, useSearchParams } from 'react-router-dom';
import { toast } from 'sonner';

const BACKEND_URL = process.env.REACT_APP_BACKEND_URL || import.meta.env.REACT_APP_BACKEND_URL;

/**
 * Enhanced Lesson List - Browse all MyMaths-style lessons
 */
const EnhancedLessonList = () => {
  const navigate = useNavigate();
  const [searchParams] = useSearchParams();
  
  const [lessons, setLessons] = useState([]);
  const [progress, setProgress] = useState([]);
  const [loading, setLoading] = useState(true);
  
  const [selectedSubject, setSelectedSubject] = useState(searchParams.get('subject') || 'math');
  const [selectedGrade, setSelectedGrade] = useState(parseInt(searchParams.get('grade')) || 2);
  
  const userId = localStorage.getItem('userId') || 'demo-student-1';

  useEffect(() => {
    fetchLessons();
    fetchProgress();
  }, [selectedSubject, selectedGrade]);

  const fetchLessons = async () => {
    try {
      setLoading(true);
      const url = `${BACKEND_URL}/api/school/enhanced-lessons?subject_id=${selectedSubject}&grade=${selectedGrade}`;
      console.log('Fetching enhanced lessons from:', url);
      
      const response = await fetch(url);
      console.log('Response status:', response.status);
      
      if (!response.ok) {
        const errorText = await response.text();
        console.error('Error response:', errorText);
        throw new Error('Failed to fetch lessons');
      }
      
      const data = await response.json();
      console.log('Fetched lessons:', data);
      setLessons(data);
    } catch (error) {
      console.error('Error fetching lessons:', error);
      toast.error('Gabim në ngarkimin e mësimeve');
    } finally {
      setLoading(false);
    }
  };

  const fetchProgress = async () => {
    try {
      const response = await fetch(
        `${BACKEND_URL}/api/school/enhanced-lessons/progress/${userId}?subject_id=${selectedSubject}`
      );
      
      if (!response.ok) throw new Error('Failed to fetch progress');
      
      const data = await response.json();
      setProgress(data);
    } catch (error) {
      console.error('Error fetching progress:', error);
    }
  };

  const getProgressForLesson = (lessonId) => {
    return progress.find(p => p.lesson_id === lessonId);
  };

  const startLesson = (lessonId) => {
    navigate(`/enhanced-lesson/${lessonId}`);
  };

  if (loading) {
    return (
      <div className="min-h-screen flex items-center justify-center bg-gradient-to-br from-teal-50 to-blue-50">
        <div className="text-center">
          <div className="animate-spin rounded-full h-16 w-16 border-b-4 border-teal-500 mx-auto"></div>
          <p className="mt-4 text-gray-600">Duke ngarkuar mësimet...</p>
        </div>
      </div>
    );
  }

  return (
    <div className="min-h-screen bg-gradient-to-br from-teal-50 via-blue-50 to-purple-50">
      {/* Header */}
      <div className="bg-white shadow-md">
        <div className="max-w-7xl mx-auto px-4 py-6">
          <div className="flex items-center justify-between">
            <button
              onClick={() => navigate('/dashboard')}
              className="flex items-center text-gray-600 hover:text-gray-900"
            >
              <svg className="w-6 h-6 mr-2" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M15 19l-7-7 7-7" />
              </svg>
              Prapa
            </button>
            
            <h1 className="text-3xl font-bold text-transparent bg-clip-text bg-gradient-to-r from-teal-600 to-blue-600">
              Mësimet Interaktive
            </h1>
            
            <div className="w-24"></div>
          </div>
        </div>
      </div>

      {/* Filters */}
      <div className="max-w-7xl mx-auto px-4 py-6">
        <div className="bg-white rounded-xl shadow-md p-4">
          <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
            {/* Subject Filter */}
            <div>
              <label className="block text-sm font-medium text-gray-700 mb-2">
                Lënda:
              </label>
              <select
                value={selectedSubject}
                onChange={(e) => setSelectedSubject(e.target.value)}
                className="w-full p-3 border-2 border-gray-300 rounded-lg focus:border-teal-500 focus:outline-none"
              >
                <option value="math">📐 Matematikë</option>
                <option value="albanian">📝 Gjuhë Shqipe</option>
                <option value="science">🔬 Shkencë</option>
              </select>
            </div>
            
            {/* Grade Filter */}
            <div>
              <label className="block text-sm font-medium text-gray-700 mb-2">
                Klasa:
              </label>
              <select
                value={selectedGrade}
                onChange={(e) => setSelectedGrade(parseInt(e.target.value))}
                className="w-full p-3 border-2 border-gray-300 rounded-lg focus:border-teal-500 focus:outline-none"
              >
                <option value="1">Klasa 1</option>
                <option value="2">Klasa 2</option>
                <option value="3">Klasa 3</option>
                <option value="4">Klasa 4</option>
                <option value="5">Klasa 5</option>
              </select>
            </div>
          </div>
        </div>
      </div>

      {/* Lessons Grid */}
      <div className="max-w-7xl mx-auto px-4 pb-12">
        {lessons.length === 0 ? (
          <div className="text-center py-12">
            <div className="text-6xl mb-4">📚</div>
            <p className="text-xl text-gray-600">Asnjë mësim i disponueshëm akoma</p>
            <p className="text-gray-500 mt-2">Kontrollo më vonë për mësime të reja!</p>
          </div>
        ) : (
          <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
            {lessons.map((lesson) => {
              const lessonProgress = getProgressForLesson(lesson.lesson_id);
              const completed = lessonProgress?.completed || false;
              const accuracy = lessonProgress?.accuracy_percentage || 0;
              const mastery = lessonProgress?.mastery_achieved || false;
              
              return (
                <div
                  key={lesson.id}
                  className="bg-white rounded-2xl shadow-lg hover:shadow-2xl transition-all duration-300 overflow-hidden group"
                >
                  {/* Card Header with Theme Color */}
                  <div className={`h-32 bg-gradient-to-br ${
                    lesson.color_theme === 'teal' ? 'from-teal-400 to-blue-500' :
                    lesson.color_theme === 'orange' ? 'from-orange-400 to-red-500' :
                    'from-purple-400 to-pink-500'
                  } relative overflow-hidden`}>
                    {/* Decorative Elements */}
                    <div className="absolute inset-0 opacity-20">
                      <div className="absolute top-4 right-4 w-20 h-20 bg-white rounded-full"></div>
                      <div className="absolute bottom-2 left-4 w-16 h-16 bg-white rounded-full"></div>
                    </div>
                    
                    {/* Chapter Badge */}
                    <div className="absolute top-4 left-4 bg-white bg-opacity-90 px-3 py-1 rounded-full">
                      <span className="text-sm font-bold text-gray-900">
                        Kapitulli {lesson.chapter_number}
                      </span>
                    </div>
                    
                    {/* Status Badge */}
                    {completed && (
                      <div className="absolute top-4 right-4">
                        {mastery ? (
                          <span className="bg-yellow-400 text-yellow-900 px-3 py-1 rounded-full text-sm font-semibold">
                            ⭐ Perfekt!
                          </span>
                        ) : (
                          <span className="bg-green-400 text-green-900 px-3 py-1 rounded-full text-sm font-semibold">
                            ✓ Përfunduar
                          </span>
                        )}
                      </div>
                    )}
                  </div>
                  
                  {/* Card Content */}
                  <div className="p-6">
                    <h3 className="text-2xl font-bold text-gray-900 mb-2">
                      {lesson.title_sq}
                    </h3>
                    
                    {lesson.subtitle_sq && (
                      <p className="text-gray-600 text-sm mb-4">{lesson.subtitle_sq}</p>
                    )}
                    
                    {/* Objectives */}
                    {lesson.objectives_sq && lesson.objectives_sq.length > 0 && (
                      <div className="mb-4">
                        <p className="text-xs font-semibold text-gray-500 mb-2">DO TË MËSOSH:</p>
                        <ul className="space-y-1">
                          {lesson.objectives_sq.slice(0, 2).map((obj, index) => (
                            <li key={index} className="text-sm text-gray-700 flex items-start">
                              <span className="text-teal-500 mr-2">•</span>
                              {obj}
                            </li>
                          ))}
                        </ul>
                      </div>
                    )}
                    
                    {/* Progress Bar */}
                    {lessonProgress && !completed && (
                      <div className="mb-4">
                        <div className="flex justify-between text-xs text-gray-600 mb-1">
                          <span>Progresi</span>
                          <span>{Math.round(accuracy)}%</span>
                        </div>
                        <div className="w-full bg-gray-200 rounded-full h-2">
                          <div
                            className="bg-gradient-to-r from-teal-500 to-blue-500 h-2 rounded-full transition-all"
                            style={{ width: `${accuracy}%` }}
                          ></div>
                        </div>
                      </div>
                    )}
                    
                    {/* Metadata */}
                    <div className="flex items-center justify-between text-sm text-gray-500 mb-4">
                      <span className="flex items-center">
                        <svg className="w-4 h-4 mr-1" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                          <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M12 8v4l3 3m6-3a9 9 0 11-18 0 9 9 0 0118 0z" />
                        </svg>
                        {lesson.estimated_time} min
                      </span>
                      <span className="px-2 py-1 bg-gray-100 rounded-full text-xs font-semibold">
                        {lesson.difficulty === 'easy' && '⭐ E lehtë'}
                        {lesson.difficulty === 'medium' && '⭐⭐ Mesatare'}
                        {lesson.difficulty === 'hard' && '⭐⭐⭐ E vështirë'}
                      </span>
                    </div>
                    
                    {/* CTA Button */}
                    <button
                      onClick={() => startLesson(lesson.lesson_id)}
                      className="w-full py-3 bg-gradient-to-r from-teal-500 to-blue-500 text-white font-semibold rounded-xl hover:from-teal-600 hover:to-blue-600 transition-all shadow-md hover:shadow-lg group-hover:scale-105"
                    >
                      {completed ? '🔄 Luaj Përsëri' : '🚀 Fillo Mësimin'}
                    </button>
                  </div>
                </div>
              );
            })}
          </div>
        )}
      </div>
    </div>
  );
};

export default EnhancedLessonList;
