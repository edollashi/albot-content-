import { useState, useEffect } from "react";
import { useSearchParams, useNavigate } from "react-router-dom";
import { Card, CardContent } from "../components/ui/card";
import { Button } from "../components/ui/button";
import { ArrowLeft, LogOut, BookOpen, Trophy, Brain, Calendar, CheckCircle, XCircle, Lightbulb, ArrowRight, Star, Award, Zap, BarChart3 } from "lucide-react";
import { toast } from "sonner";
import StudentSidebar from "../components/StudentSidebar";
import AchievementBadge from "../components/AchievementBadge";
import LevelProgress from "../components/LevelProgress";
import '../styles/quiz-animations.css';

const BACKEND_URL = process.env.REACT_APP_BACKEND_URL || "";

export default function StudentDashboardClean() {
  const [searchParams] = useSearchParams();
  const navigate = useNavigate();
  const studentId = searchParams.get('studentId');
  
  const [student, setStudent] = useState(null);
  const [gradesData, setGradesData] = useState([]);
  const [attendanceData, setAttendanceData] = useState([]);
  const [recommendations, setRecommendations] = useState([]);
  const [completedQuizzes, setCompletedQuizzes] = useState([]);
  const [loading, setLoading] = useState(true);
  
  // New state for gamification
  const [userLevel, setUserLevel] = useState(1);
  const [userXP, setUserXP] = useState(0);
  const [userCoins, setUserCoins] = useState(0);
  const [equippedAvatar, setEquippedAvatar] = useState(null);
  const [achievements, setAchievements] = useState({
    perfect_score: false,
    fast_learner: false,
    star_student: false,
    perfect_attendance: false,
    quiz_master: false,
    rising_star: false
  });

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
    if (studentId) {
      loadStudentData();
      loadProgressAndStats();
    }
  }, [studentId, searchParams.get('refresh')]); // Reload when refresh param changes
  
  const loadProgressAndStats = async () => {
    try {
      // Load user coins
      const coinsRes = await fetch(`${BACKEND_URL}/api/coins-shop/coins/${studentId}`);
      if (coinsRes.ok) {
        const coinsData = await coinsRes.json();
        setUserCoins(coinsData.coins || 0);
      }
      
      // Load user inventory (equipped avatar)
      const invRes = await fetch(`${BACKEND_URL}/api/coins-shop/inventory/${studentId}`);
      if (invRes.ok) {
        const invData = await invRes.json();
        setEquippedAvatar(invData.equipped_avatar);
      }
      
      // Load progress
      const progressRes = await fetch(`${BACKEND_URL}/api/progress/${studentId}`);
      if (progressRes.ok) {
        const data = await progressRes.json();
        const progressList = data.progress || [];
        console.log('Progress loaded:', progressList.length, 'quizzes');
        
        // Update completed quizzes
        const sorted = progressList.sort((a, b) => 
          new Date(b.completed_at || b.timestamp) - new Date(a.completed_at || a.timestamp)
        );
        setCompletedQuizzes(sorted.slice(0, 10));
        
        // Calculate XP and level from progress
        const totalXP = progressList.length * 10;
        const level = Math.floor(totalXP / 100) + 1;
        setUserXP(totalXP);
        setUserLevel(level);
        
        // Calculate achievements
        const perfectScores = progressList.filter(p => p.percentage === 100).length;
        const totalQuizzes = progressList.length;
        
        setAchievements({
          perfect_score: perfectScores > 0,
          fast_learner: totalQuizzes >= 3,
          star_student: perfectScores >= 2,
          perfect_attendance: false, // Based on attendance data
          quiz_master: totalQuizzes >= 5,
          rising_star: totalXP >= 50
        });
      }
    } catch (error) {
      console.error('Error loading progress:', error);
    }
  };

  const loadStudentData = async () => {
    try {
      // Try to load student info from attendance-grades API first
      let studentData = null;
      const studentRes = await fetch(`${BACKEND_URL}/api/attendance-grades/users/${studentId}`);
      if (studentRes.ok) {
        studentData = await studentRes.json();
      } else {
        // Fallback to demo students API
        const demoRes = await fetch(`${BACKEND_URL}/api/students/${studentId}`);
        if (demoRes.ok) {
          studentData = await demoRes.json();
        }
      }
      
      if (studentData) {
        setStudent(studentData);
      } else {
        // Create demo student data as last resort
        setStudent({
          id: studentId,
          first_name: "Luan",
          last_name: "Dervishi",
          name: "Luan Dervishi",
          email: "luan.dervishi@student.al",
          class_name: "Klasa 2A",
          grade: 2
        });
      }

      // Load grades
      const gradesRes = await fetch(`${BACKEND_URL}/api/attendance-grades/grades?student_id=${studentId}`);
      if (gradesRes.ok) {
        const grades = await gradesRes.json();
        setGradesData(grades);
      }

      // Load attendance
      const attendanceRes = await fetch(`${BACKEND_URL}/api/attendance-grades/attendance?student_id=${studentId}`);
      if (attendanceRes.ok) {
        const attendance = await attendanceRes.json();
        setAttendanceData(attendance);
      }

      // Load recommendations
      const recommendationsRes = await fetch(`${BACKEND_URL}/api/school/recommendations/student/${studentId}`);
      if (recommendationsRes.ok) {
        const recs = await recommendationsRes.json();
        console.log('Recommendations loaded:', recs);
        setRecommendations(recs);
      }

      // Load completed quizzes
      const quizzesRes = await fetch(`${BACKEND_URL}/api/progress/${studentId}`);
      if (quizzesRes.ok) {
        const data = await quizzesRes.json();
        const progress = data.progress || data; // Handle both formats
        console.log('✅ Loaded progress:', progress.length, 'quizzes');
        // Sort by date, most recent first
        const sorted = progress.sort((a, b) => new Date(b.completed_at || b.timestamp) - new Date(a.completed_at || a.timestamp));
        setCompletedQuizzes(sorted.slice(0, 10)); // Show last 10 quizzes
        console.log('✅ Set completedQuizzes:', sorted.length);
      } else {
        console.error('❌ Failed to load progress:', quizzesRes.status);
      }

      // Recalculate achievements after data loads
      recalculateAchievements();
    } catch (error) {
      console.error("Error loading student data:", error);
      // Don't show error toast for demo students - data may not exist
      if (!studentId.startsWith('student-2a-')) {
        toast.error("Gabim në ngarkimin e të dhënave");
      }
    }
    setLoading(false);
  };

  // Helper to recalculate achievements (called after data loads)
  const recalculateAchievements = () => {
    if (gradesData.length === 0 && attendanceData.length === 0) return;
    
    const newAchievements = { ...achievements };
    let totalXP = 0;

    // Perfect Score
    const hasPerfectScore = gradesData.some(g => g.grade_value === 5.0);
    newAchievements.perfect_score = hasPerfectScore;
    if (hasPerfectScore) totalXP += 100;

    // Fast Learner
    const quizCount = gradesData.length;
    newAchievements.fast_learner = quizCount >= 5;
    if (quizCount >= 5) totalXP += 150;

    // Star Student
    const overallAverageNum = gradesData.length > 0 ? 
      parseFloat((gradesData.reduce((acc, g) => acc + g.grade_value, 0) / gradesData.length).toFixed(1)) : 0;
    newAchievements.star_student = overallAverageNum >= 4.0;
    if (overallAverageNum >= 4.0) totalXP += 200;

    // Perfect Attendance
    const absenceCount = getAbsenceCount();
    newAchievements.perfect_attendance = absenceCount === 0 && getTotalDays() > 0;
    if (newAchievements.perfect_attendance) totalXP += 250;

    // Quiz Master
    newAchievements.quiz_master = quizCount >= 10;
    if (quizCount >= 10) totalXP += 300;

    // Rising Star
    if (gradesData.length >= 3) {
      const recentGrades = gradesData.slice(-3);
      const olderGrades = gradesData.slice(0, -3);
      if (olderGrades.length > 0) {
        const recentAvg = recentGrades.reduce((sum, g) => sum + g.grade_value, 0) / recentGrades.length;
        const olderAvg = olderGrades.reduce((sum, g) => sum + g.grade_value, 0) / olderGrades.length;
        newAchievements.rising_star = recentAvg > olderAvg;
        if (newAchievements.rising_star) totalXP += 175;
      }
    }

    // Additional XP
    totalXP += quizCount * 20;

    // Calculate level
    const calculatedLevel = Math.floor(totalXP / 100) + 1;

    setAchievements(newAchievements);
    setUserXP(totalXP);
    setUserLevel(calculatedLevel);
  };

  const handleLogout = () => {
    localStorage.removeItem("token");
    localStorage.removeItem("user");
    navigate("/login");
    toast.success("U shkëputët me sukses");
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

  const getOverallAverage = () => {
    if (gradesData.length === 0) return '-';
    const sum = gradesData.reduce((acc, g) => acc + g.grade_value, 0);
    return (sum / gradesData.length).toFixed(1);
  };

  const getGradeColor = (value) => {
    if (value >= 4) return 'bg-green-100 text-green-800';
    if (value >= 3) return 'bg-blue-100 text-blue-800';
    if (value >= 2) return 'bg-yellow-100 text-yellow-800';
    return 'bg-red-100 text-red-800';
  };

  const getAbsenceCount = () => {
    return attendanceData.filter(a => a.status === 'absent').length;
  };

  const getTotalDays = () => {
    return attendanceData.length;
  };

  const getAttendancePercentage = () => {
    const total = getTotalDays();
    if (total === 0) return 100;
    const absences = getAbsenceCount();
    return Math.round(((total - absences) / total) * 100);
  };

  const getAbsenceDates = () => {
    return attendanceData
      .filter(a => a.status === 'absent')
      .map(a => a.date)
      .slice(0, 5); // Show max 5 dates
  };

  if (loading) {
    return (
      <div className="min-h-screen bg-gradient-to-b from-blue-50 to-purple-50 flex items-center justify-center">
        <div className="text-2xl">Duke ngarkuar...</div>
      </div>
    );
  }

  const gradesBySubject = getGradesBySubject();
  const overallAverage = getOverallAverage();

  return (
    <div className="min-h-screen bg-gradient-to-b from-blue-50 to-purple-50 flex">
      {/* Sidebar */}
      <StudentSidebar user={student} onLogout={handleLogout} />
      
      {/* Main Content */}
      <div className="flex-1 lg:ml-64 transition-all duration-300">
        {/* Header with Avatar */}
        <div className="bg-gradient-to-r from-purple-600 via-pink-500 to-blue-500 shadow-xl sticky top-0 z-10">
          <div className="max-w-7xl mx-auto px-4 py-6">
            <div className="flex items-center justify-between">
              {/* Avatar and Name */}
              <div className="flex items-center gap-6">
                {/* Avatar Display */}
                <div className="relative">
                  <div className="w-24 h-24 bg-white rounded-full flex items-center justify-center shadow-2xl border-4 border-yellow-300 transform hover:scale-110 transition-all duration-300">
                    <div className="text-6xl">
                      {(() => {
                        // Map avatar item_id to emoji
                        const avatarMap = {
                          'avatar_rocket': '🚀',
                          'avatar_star': '⭐',
                          'avatar_crown': '👑',
                          'avatar_trophy': '🏆',
                          'avatar_wizard': '🧙',
                          'avatar_robot': '🤖',
                          'avatar_unicorn': '🦄',
                          'avatar_fire': '🔥',
                          'avatar_lightning': '⚡',
                          'avatar_brain': '🧠'
                        };
                        
                        // If avatar is equipped, show it
                        if (equippedAvatar && avatarMap[equippedAvatar]) {
                          return avatarMap[equippedAvatar];
                        }
                        
                        // Default emoji based on gender
                        const gender = student?.gender || 'male';
                        return gender === 'female' ? '👩‍🎓' : '👨‍🎓';
                      })()}
                    </div>
                  </div>
                  {equippedAvatar && (
                    <div className="absolute -bottom-1 -right-1 bg-yellow-400 rounded-full p-1 shadow-lg">
                      <Zap className="w-4 h-4 text-yellow-900" />
                    </div>
                  )}
                </div>
                
                {/* Name and Level */}
                <div className="text-white">
                  <h1 className="text-3xl font-bold drop-shadow-lg">
                    {student?.first_name} {student?.last_name}
                  </h1>
                  <div className="flex items-center gap-3 mt-2">
                    <div className="bg-white/20 backdrop-blur-sm rounded-full px-4 py-1">
                      <span className="text-sm font-semibold">Niveli {userLevel}</span>
                    </div>
                    <div className="bg-yellow-400 text-yellow-900 rounded-full px-4 py-1 font-bold flex items-center gap-1 shadow-lg">
                      <span className="text-lg">🪙</span>
                      <span>{userCoins}</span>
                    </div>
                  </div>
                </div>
              </div>
              
              {/* Action Buttons */}
              <div className="flex gap-3">
                <Button
                  onClick={() => navigate(`/student/profile/edit?studentId=${studentId}`)}
                  variant="outline"
                  className="bg-white/20 backdrop-blur-sm hover:bg-white/30 text-white border-2 border-white font-bold px-4 py-3 text-base shadow-lg transform hover:scale-105 transition-all"
                >
                  ⚙️ Profili
                </Button>
                <Button
                  onClick={() => navigate('/shop')}
                  className="bg-yellow-400 hover:bg-yellow-500 text-yellow-900 font-bold px-6 py-3 text-lg shadow-xl transform hover:scale-105 transition-all"
                >
                  🛍️ Shop
                </Button>
              </div>
            </div>
          </div>
        </div>

      <div className="max-w-7xl mx-auto px-4 py-6">
        {/* Stats Cards */}
        <div className="grid grid-cols-1 md:grid-cols-4 gap-6 mb-6">
          <Card className="bg-gradient-to-br from-blue-500 to-purple-500 text-white">
            <CardContent className="p-6">
              <div className="flex items-center justify-between">
                <div>
                  <div className="text-sm opacity-90">Mesatarja Totale</div>
                  <div className="text-4xl font-bold mt-2">{overallAverage}</div>
                </div>
                <Trophy className="w-12 h-12 opacity-80" />
              </div>
            </CardContent>
          </Card>

          <Card className="bg-gradient-to-br from-green-500 to-teal-500 text-white">
            <CardContent className="p-6">
              <div className="flex items-center justify-between">
                <div>
                  <div className="text-sm opacity-90">Lëndë</div>
                  <div className="text-4xl font-bold mt-2">{Object.keys(gradesBySubject).length}</div>
                </div>
                <BookOpen className="w-12 h-12 opacity-80" />
              </div>
            </CardContent>
          </Card>

          <Card className="bg-gradient-to-br from-orange-500 to-pink-500 text-white">
            <CardContent className="p-6">
              <div className="flex items-center justify-between">
                <div>
                  <div className="text-sm opacity-90">Nota Totale</div>
                  <div className="text-4xl font-bold mt-2">{gradesData.length}</div>
                </div>
                <Brain className="w-12 h-12 opacity-80" />
              </div>
            </CardContent>
          </Card>

          <Card className={`bg-gradient-to-br ${getAbsenceCount() === 0 ? 'from-green-500 to-emerald-500' : 'from-red-500 to-rose-500'} text-white`}>
            <CardContent className="p-6">
              <div className="flex items-center justify-between">
                <div>
                  <div className="text-sm opacity-90">Prania</div>
                  <div className="text-4xl font-bold mt-2">{getAttendancePercentage()}%</div>
                </div>
                {getAbsenceCount() === 0 ? (
                  <CheckCircle className="w-12 h-12 opacity-80" />
                ) : (
                  <Calendar className="w-12 h-12 opacity-80" />
                )}
              </div>
            </CardContent>
          </Card>
        </div>

        {/* Quick Stats Button */}
        <div className="mb-6">
          <Button
            onClick={() => navigate('/stats')}
            className="w-full bg-gradient-to-r from-indigo-500 to-purple-600 hover:from-indigo-600 hover:to-purple-700 text-white py-6 text-lg font-bold shadow-xl flex items-center justify-center gap-3"
          >
            <BarChart3 className="w-6 h-6" />
            Shiko Statistika të Detajuara
            <ArrowRight className="w-6 h-6" />
          </Button>
        </div>

        {/* Level Progress Section */}
        <div className="mb-6">
          <LevelProgress currentXP={userXP} level={userLevel} />
        </div>

        {/* Achievements Section */}
        <Card className="mb-6 bg-gradient-to-br from-amber-50 to-orange-50 border-2 border-amber-200">
          <CardContent className="p-6">
            <div className="flex items-center gap-3 mb-6">
              <Award className="w-8 h-8 text-amber-600" />
              <div>
                <h3 className="text-2xl font-bold text-amber-900">Arritjet e Tua</h3>
                <p className="text-sm text-amber-700">Çlironi medaljë të reja duke bërë kuize dhe duke mësuar!</p>
              </div>
            </div>

            <div className="grid grid-cols-3 sm:grid-cols-6 gap-6 justify-items-center">
              <AchievementBadge type="perfect_score" earned={achievements.perfect_score} size="md" />
              <AchievementBadge type="fast_learner" earned={achievements.fast_learner} size="md" />
              <AchievementBadge type="star_student" earned={achievements.star_student} size="md" />
              <AchievementBadge type="perfect_attendance" earned={achievements.perfect_attendance} size="md" />
              <AchievementBadge type="quiz_master" earned={achievements.quiz_master} size="md" />
              <AchievementBadge type="rising_star" earned={achievements.rising_star} size="md" />
            </div>

            {/* Achievement progress stats */}
            <div className="mt-6 pt-6 border-t border-amber-200">
              <div className="grid grid-cols-2 sm:grid-cols-3 gap-4 text-center">
                <div>
                  <div className="text-3xl font-bold text-amber-900">
                    {Object.values(achievements).filter(a => a).length}/6
                  </div>
                  <div className="text-sm text-amber-700">Arritje të Fituara</div>
                </div>
                <div>
                  <div className="text-3xl font-bold text-purple-900">{userLevel}</div>
                  <div className="text-sm text-purple-700">Niveli Aktual</div>
                </div>
                <div className="hidden sm:block">
                  <div className="text-3xl font-bold text-green-900">{userXP}</div>
                  <div className="text-sm text-green-700">Total XP</div>
                </div>
              </div>
            </div>
          </CardContent>
        </Card>

        {/* Attendance Details - Only show if there are absences */}
        {getAbsenceCount() > 0 && (
          <Card className="mb-6 border-red-200 bg-red-50">
            <CardContent className="p-6">
              <div className="flex items-start gap-4">
                <XCircle className="w-8 h-8 text-red-500 flex-shrink-0 mt-1" />
                <div className="flex-1">
                  <h3 className="text-lg font-bold text-red-900 mb-2">
                    Ke {getAbsenceCount()} mungesë nga {getTotalDays()} ditë
                  </h3>
                  <p className="text-sm text-red-700 mb-3">
                    Mundohu të jesh i rregullt në shkollë për të pasur rezultate më të mira! 📚
                  </p>
                  {getAbsenceDates().length > 0 && (
                    <div className="bg-white rounded-lg p-3 border border-red-200">
                      <div className="text-sm font-semibold text-red-900 mb-2">Ditët e munguara:</div>
                      <div className="flex flex-wrap gap-2">
                        {getAbsenceDates().map((date, idx) => (
                          <span key={idx} className="px-3 py-1 bg-red-100 text-red-700 rounded-full text-sm">
                            📅 {new Date(date).toLocaleDateString('sq-AL')}
                          </span>
                        ))}
                      </div>
                    </div>
                  )}
                </div>
              </div>
            </CardContent>
          </Card>
        )}

        {/* Perfect Attendance Message */}
        {getAbsenceCount() === 0 && getTotalDays() > 0 && (
          <Card className="mb-6 border-green-200 bg-green-50">
            <CardContent className="p-6">
              <div className="flex items-center gap-4">
                <CheckCircle className="w-12 h-12 text-green-500" />
                <div>
                  <h3 className="text-lg font-bold text-green-900">
                    🎉 Prania e Përsosur!
                  </h3>
                  <p className="text-green-700">
                    Urime! Nuk ke asnjë mungesë. Vazhdo kështu! 🌟
                  </p>
                </div>
              </div>
            </CardContent>
          </Card>
        )}


        {/* Recommendations Section - INTELLIGENT */}
        {recommendations.length > 0 && (
          <Card className="mb-6 border-purple-200 bg-gradient-to-r from-purple-50 to-pink-50">
            <CardContent className="p-6">
              <div className="flex items-start gap-4">
                <Lightbulb className="w-8 h-8 text-purple-500 flex-shrink-0 mt-1" />
                <div className="flex-1">
                  <h3 className="text-lg font-bold text-purple-900 mb-3 flex items-center gap-2">
                    <Star className="w-5 h-5" />
                    Rekomanduar për ty
                  </h3>
                  <div className={`grid grid-cols-1 ${recommendations.length >= 2 ? 'md:grid-cols-2' : ''} gap-4`}>
                    {recommendations.map((rec, idx) => (
                      <div 
                        key={idx}
                        className={`bg-white rounded-lg p-4 border ${
                          rec.priority === 'high' ? 'border-red-300 bg-red-50' : 
                          rec.priority === 'medium' ? 'border-purple-200' : 'border-blue-200'
                        } hover:shadow-md transition-shadow`}
                      >
                        <div className="flex items-center gap-3 mb-2">
                          <div className="text-3xl">{rec.icon}</div>
                          <div>
                            <div className={`font-semibold ${
                              rec.priority === 'high' ? 'text-red-900' : 
                              rec.priority === 'medium' ? 'text-purple-900' : 'text-blue-900'
                            }`}>
                              {rec.title}
                            </div>
                            <div className={`text-sm ${
                              rec.priority === 'high' ? 'text-red-700' : 
                              rec.priority === 'medium' ? 'text-purple-700' : 'text-blue-700'
                            }`}>
                              {rec.description}
                            </div>
                          </div>
                        </div>
                        <Button
                          size="sm"
                          className={`w-full mt-2 ${
                            rec.priority === 'high' ? 'bg-red-600 hover:bg-red-700' : 
                            rec.priority === 'medium' ? 'bg-purple-600 hover:bg-purple-700' : 'bg-blue-600 hover:bg-blue-700'
                          }`}
                          onClick={() => navigate(rec.link)}
                        >
                          {rec.type === 'quiz' ? 'Fillo Tani' : rec.type === 'lesson' ? 'Mëso Tani' : 'Luaj Tani'}
                          <ArrowRight className="w-4 h-4 ml-1" />
                        </Button>
                      </div>
                    ))}
                  </div>
                  <p className="text-xs text-purple-600 mt-3">
                    💡 Këto rekomandime janë bazuar në aktivitetin dhe performancën tënde
                  </p>
                </div>
              </div>
            </CardContent>
          </Card>
        )}

        {/* Quick Actions */}
        <div className="grid grid-cols-1 md:grid-cols-2 gap-6 mb-6">
          <Card 
            className="cursor-pointer hover:shadow-lg transition-shadow"
            onClick={() => navigate(`/subject-quizzes?userId=${studentId}`)}
          >
            <CardContent className="p-8">
              <div className="text-center">
                <div className="text-6xl mb-4">📝</div>
                <h3 className="text-2xl font-bold mb-2">Kuizet</h3>
                <p className="text-gray-600">Praktiko me kuize për të gjitha lëndët</p>
              </div>
            </CardContent>
          </Card>

          <Card 
            className="cursor-pointer hover:shadow-lg transition-shadow"
            onClick={() => navigate('/lesson-select')}
          >
            <CardContent className="p-8">
              <div className="text-center">
                <div className="text-6xl mb-4">📚</div>
                <h3 className="text-2xl font-bold mb-2">Mësimet</h3>
                <p className="text-gray-600">Mëso me mësime interaktive</p>
              </div>
            </CardContent>
          </Card>
        </div>

        {/* Recently Completed Quizzes - ALWAYS SHOW */}
        {true && (
          <div className="mb-8">
            <div className="flex items-center justify-between mb-4">
              <h2 className="text-2xl font-bold flex items-center gap-2">
                <CheckCircle className="w-6 h-6 text-green-600" />
                Kuizet e Bëra
              </h2>
              <Button 
                variant="outline" 
                size="sm"
                onClick={() => navigate('/detailed-stats')}
              >
                Shiko të Gjitha <ArrowRight className="w-4 h-4 ml-2" />
              </Button>
            </div>
            
            <Card>
              <CardContent className="p-6">
                {completedQuizzes.length === 0 ? (
                  <div className="text-center text-gray-500 py-4">
                    Nuk ka kuize të bëra akoma. Fillo një kuiz!
                  </div>
                ) : (
                  <div className="space-y-3">
                    {completedQuizzes.map((quiz, idx) => (
                    <div 
                      key={idx} 
                      className="flex items-center justify-between p-4 bg-gray-50 hover:bg-gray-100 rounded-lg transition-colors"
                    >
                      <div className="flex items-center gap-3">
                        <div className={`w-10 h-10 rounded-full flex items-center justify-center ${
                          quiz.percentage >= 80 ? 'bg-green-100 text-green-600' :
                          quiz.percentage >= 60 ? 'bg-yellow-100 text-yellow-600' :
                          'bg-red-100 text-red-600'
                        }`}>
                          {quiz.percentage >= 80 ? '🌟' : quiz.percentage >= 60 ? '👍' : '📖'}
                        </div>
                        <div>
                          <div className="font-semibold">{quiz.quiz_title || 'Kuiz'}</div>
                          <div className="text-sm text-gray-500">
                            {new Date(quiz.completed_at).toLocaleDateString('sq-AL')}
                          </div>
                        </div>
                      </div>
                      <div className="text-right">
                        <div className={`text-2xl font-bold ${
                          quiz.percentage >= 80 ? 'text-green-600' :
                          quiz.percentage >= 60 ? 'text-yellow-600' :
                          'text-red-600'
                        }`}>
                          {quiz.percentage}%
                        </div>
                        <div className="text-sm text-gray-500">
                          {quiz.score}/{quiz.total}
                        </div>
                      </div>
                    </div>
                  ))}
                  </div>
                )}
              </CardContent>
            </Card>
          </div>
        )}

        {/* Grades by Subject */}
        <div className="space-y-6">
          <h2 className="text-2xl font-bold">Notat e Mia</h2>
          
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
      </div>
      </div>
    </div>
  );
}
