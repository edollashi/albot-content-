import { useState, useEffect } from "react";
import "./App.css";
import { BrowserRouter, Routes, Route, useNavigate } from "react-router-dom";
import axios from "axios";
import LandingPage from "./pages/LandingPage";
import Home from "./pages/Home";
import StudentRegister from "./pages/StudentRegister";
import SubjectSelection from "./pages/SubjectSelection";
import ModuleView from "./pages/ModuleView";
import TimesTableRockStars from "./pages/TimesTableRockStars";
import QuizView from "./pages/QuizView";
import InteractiveQuizView from "./pages/InteractiveQuizView";
import Dashboard from "./pages/Dashboard";
import TeacherDashboard from "./pages/TeacherDashboard";
import CurriculumView from "./pages/CurriculumView";
import TimetableView from "./pages/TimetableView";
import ParentDashboard from "./pages/ParentDashboard";
import DiasporaHub from "./pages/DiasporaHub";
import AtomStyleDashboard from "./pages/AtomStyleDashboard";
import AdaptiveDashboard from "./pages/AdaptiveDashboard";
import AIQuizGenerator from "./pages/AIQuizGenerator";
import ProgressAnalytics from "./pages/ProgressAnalytics";
import TeacherAssignments from "./pages/TeacherAssignments";
import AvatarShop from "./pages/AvatarShop";
import MyRobot from "./pages/MyRobot";
import Shop from "./pages/Shop";
import Leaderboard from "./pages/Leaderboard";
import DetailedStats from "./pages/DetailedStats";
import SubjectQuizzes from "./pages/SubjectQuizzes";
import QuizSubjectSelect from "./pages/QuizSubjectSelect";
import LessonViewer from "./pages/LessonViewer";
import InteractiveLessonViewer from "./pages/InteractiveLessonViewer";
import LessonList from "./pages/LessonList";
import LessonSubjectSelect from "./pages/LessonSubjectSelect";
import EnhancedLessonViewer from "./pages/EnhancedLessonViewer";
import EnhancedLessonList from "./pages/EnhancedLessonList";
import TeacherAttendanceGrades from "./pages/TeacherAttendanceGrades";
import TeacherGradesAttendance from "./pages/TeacherGradesAttendance";
import TeacherDashboardClean from "./pages/TeacherDashboardClean";
import ParentDashboardClean from "./pages/ParentDashboardClean";
import StudentDashboardClean from "./pages/StudentDashboardClean";
import StudentProfileEdit from "./pages/StudentProfileEdit";
import LoginCredentialsView from "./pages/LoginCredentialsView";
import Login from "./pages/Login";
import ParentAttendanceGrades from "./pages/ParentAttendanceGrades";
import TeacherStudentPerformance from "./pages/TeacherStudentPerformance";
import TestEnhancedAPI from "./pages/TestEnhancedAPI";
import TeacherMessages from "./pages/TeacherMessages";
import TeacherMainDashboard from "./pages/TeacherMainDashboard";
import TeacherDashboardFull from "./pages/TeacherDashboardFull";
import TeacherFullDashboard from "./pages/TeacherFullDashboard";
import { Toaster } from "./components/ui/sonner";

// Import API utilities
import { API, API_BASE_URL as BACKEND_URL } from './utils/api';
export { API };

function App() {
  return (
    <div className="App">
      <BrowserRouter>
        <Routes>
          <Route path="/" element={<Login />} />
          <Route path="/home" element={<LandingPage />} />
          <Route path="/old-home" element={<Home />} />
          
          {/* Student Routes */}
          <Route path="/student/register" element={<StudentRegister />} />
          <Route path="/subjects" element={<SubjectSelection />} />
          <Route path="/module/:moduleId" element={<ModuleView />} />
          <Route path="/subject-quizzes" element={<QuizSubjectSelect />} />
          <Route path="/subject/:subjectId/quizzes" element={<SubjectQuizzes />} />
          <Route path="/quiz/:quizId" element={<QuizView />} />
          <Route path="/interactive-quiz/:quizId" element={<InteractiveQuizView />} />
          <Route path="/times-table-rock-stars" element={<TimesTableRockStars />} />
          <Route path="/shop" element={<Shop />} />
          <Route path="/leaderboard" element={<Leaderboard />} />
          <Route path="/stats" element={<DetailedStats />} />
          <Route path="/dashboard/:userId" element={<Dashboard />} />
          
          {/* Lesson Routes (MyMaths-style) */}
          <Route path="/lesson-select" element={<LessonSubjectSelect />} />
          <Route path="/lessons" element={<LessonList />} />
          <Route path="/lesson/:lessonId" element={<InteractiveLessonViewer />} />
          <Route path="/lesson-old/:lessonId" element={<LessonViewer />} />
          
          {/* Enhanced Lessons (MyMaths + Atom Fusion) */}
          <Route path="/enhanced-lessons" element={<EnhancedLessonList />} />
          <Route path="/enhanced-lesson/:lessonId" element={<EnhancedLessonViewer />} />
          
          {/* Attendance & Grades */}
          <Route path="/teacher/attendance-grades" element={<TeacherAttendanceGrades />} />
          <Route path="/teacher/grades-attendance" element={<TeacherGradesAttendance />} />
          <Route path="/teacher-dashboard" element={<TeacherMainDashboard />} />
          <Route path="/login" element={<Login />} />
          <Route path="/teacher/clean" element={<TeacherDashboardClean />} />
          <Route path="/parent/dashboard" element={<ParentDashboardClean />} />
          <Route path="/student/dashboard" element={<StudentDashboardClean />} />
          <Route path="/student/profile/edit" element={<StudentProfileEdit />} />
          <Route path="/parent/attendance-grades" element={<ParentAttendanceGrades />} />
          <Route path="/teacher/student-performance" element={<TeacherStudentPerformance />} />
          
          {/* Test page */}
          <Route path="/test-enhanced-api" element={<TestEnhancedAPI />} />
          
          {/* Teacher Routes */}
          <Route path="/teacher/login" element={<TeacherDashboard />} />
          <Route path="/teacher" element={<TeacherDashboard />} />
          <Route path="/teacher/messages" element={<TeacherMessages />} />
          <Route path="/teacher/curriculum" element={<CurriculumView />} />
          <Route path="/teacher/timetable/:classId" element={<TimetableView />} />
          <Route path="/teacher/login-credentials" element={<TeacherFullDashboard />} />
          <Route path="/teacher/dashboard-full" element={<TeacherDashboardFull />} />
          <Route path="/teacher/panel" element={<TeacherDashboardFull />} />
          
          {/* Parent Routes */}
          <Route path="/parent" element={<ParentDashboard />} />
          <Route path="/parent/dashboard" element={<ParentDashboard />} />
          
          {/* Diaspora Routes */}
          <Route path="/diaspora" element={<DiasporaHub />} />
          <Route path="/diaspora/hub" element={<DiasporaHub />} />
          
          {/* Atom Style Learning Dashboard */}
          <Route path="/learn" element={<AtomStyleDashboard />} />
          <Route path="/adaptive-learning" element={<AtomStyleDashboard />} />
          
          {/* Adaptive Learning Dashboard (AI-powered) */}
          <Route path="/adaptive" element={<AdaptiveDashboard />} />
          <Route path="/adaptive-dashboard" element={<AdaptiveDashboard />} />
          
          {/* AI Quiz Generator */}
          <Route path="/ai-quiz" element={<AIQuizGenerator />} />
          <Route path="/generate-quiz" element={<AIQuizGenerator />} />
          
          {/* Progress Analytics */}
          <Route path="/analytics" element={<ProgressAnalytics />} />
          <Route path="/progress" element={<ProgressAnalytics />} />
          
          {/* Teacher Assignments */}
          <Route path="/teacher/assignments" element={<TeacherAssignments />} />
          
          {/* Avatar Shop */}
          <Route path="/avatar-shop" element={<AvatarShop />} />
          <Route path="/my-robot" element={<MyRobot />} />
          
          {/* Parent Routes */}
          <Route path="/parent/login" element={<Home />} />
          
          {/* Diaspora Routes */}
          <Route path="/diaspora/register" element={<StudentRegister />} />
        </Routes>
      </BrowserRouter>
      <Toaster position="top-center" richColors />
    </div>
  );
}

export default App;