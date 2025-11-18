import React, { useState, useEffect } from "react";
import { useNavigate } from "react-router-dom";
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from "../components/ui/card";
import { Button } from "../components/ui/button";
import { 
  ArrowLeft, Plus, Award, Calendar, Users, 
  CheckCircle2, Clock, BookOpen, Target
} from "lucide-react";
import { toast } from "sonner";

const BACKEND_URL = process.env.REACT_APP_BACKEND_URL || "https://learning-platform-23.preview.emergentagent.com";

export default function TeacherAssignments() {
  const navigate = useNavigate();
  const [teacher, setTeacher] = useState(null);
  const [showCreateForm, setShowCreateForm] = useState(false);
  const [assignments, setAssignments] = useState([]);
  const [availableQuizzes, setAvailableQuizzes] = useState([]);
  const [classes, setClasses] = useState([]);
  
  const [formData, setFormData] = useState({
    title: "",
    description: "",
    quiz_id: "",
    class_id: "",
    due_date: "",
    age_group: ""
  });

  useEffect(() => {
    const teacherData = localStorage.getItem("albot_teacher");
    if (teacherData) {
      const parsed = JSON.parse(teacherData);
      setTeacher(parsed);
      loadData(parsed);
    }
  }, []);

  const loadData = async (teacherData) => {
    try {
      // Load classes
      const classesRes = await fetch(`${BACKEND_URL}/api/classes?school_id=${teacherData.school_id}`);
      if (classesRes.ok) {
        const data = await classesRes.json();
        setClasses(data);
      }

      // Load available quizzes grouped by age
      const quizzesRes = await fetch(`${BACKEND_URL}/api/quizzes`);
      if (quizzesRes.ok) {
        const data = await quizzesRes.json();
        setAvailableQuizzes(data);
      }

      // Load existing assignments (would be from backend)
      setAssignments([
        {
          id: "demo-1",
          title: "Matematikë - Mbledhja",
          quiz_name: "Mbledhje dhe Zbritje",
          class_name: "Klasa 4A",
          due_date: "2025-11-15",
          status: "active",
          completed: 12,
          total: 25
        }
      ]);
      
    } catch (error) {
      console.error("Error loading data:", error);
    }
  };

  const handleCreateAssignment = async () => {
    if (!formData.title || !formData.quiz_id || !formData.class_id || !formData.due_date) {
      toast.error("Plotëso të gjitha fushat!");
      return;
    }

    try {
      // POST to backend API
      const response = await fetch(`${BACKEND_URL}/api/school/assignments`, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({
          teacher_id: teacher.id,
          class_id: formData.class_id,
          quiz_ids: [formData.quiz_id],
          title_sq: formData.title,
          title_en: formData.title,
          description_sq: formData.description || "",
          description_en: formData.description || "",
          due_date: new Date(formData.due_date).toISOString()
        })
      });

      if (response.ok) {
        const newAssignment = await response.json();
        
        // Get class name for display
        const selectedClass = classes.find(c => c.id === formData.class_id);
        const selectedQuiz = availableQuizzes.find(q => (q.id || q.quiz_id) === formData.quiz_id);
        
        // Add to state with display data
        setAssignments([{
          ...newAssignment,
          quiz_name: selectedQuiz?.title_sq || "Kuiz",
          class_name: selectedClass ? `Klasa ${selectedClass.grade}${selectedClass.section}` : "Klasa",
          status: "active",
          completed: 0,
          total: selectedClass?.student_count || 0
        }, ...assignments]);
        
        toast.success("Detyra u caktua me sukses! 🎉");
        setShowCreateForm(false);
        setFormData({
          title: "",
          description: "",
          quiz_id: "",
          class_id: "",
          due_date: "",
          age_group: ""
        });
      } else {
        toast.error("Gabim në krijimin e detyrës");
      }
    } catch (error) {
      console.error("Error creating assignment:", error);
      toast.error("Gabim në krijimin e detyrës");
    }
  };

  const filteredQuizzes = formData.age_group 
    ? availableQuizzes.filter(q => q.age_group === formData.age_group || q.grade <= 6)
    : availableQuizzes;

  return (
    <div className="min-h-screen bg-gradient-to-br from-blue-50 via-indigo-50 to-purple-50">
      {/* Header */}
      <div className="bg-gradient-to-r from-indigo-600 to-purple-600 text-white">
        <div className="container mx-auto px-4 py-8">
          <Button
            variant="ghost"
            onClick={() => navigate("/teacher")}
            className="text-white hover:bg-white/10 mb-4"
          >
            <ArrowLeft className="w-5 h-5 mr-2" />
            Kthehu
          </Button>
          <div className="flex items-center justify-between">
            <div>
              <h1 className="text-3xl font-bold mb-2" style={{fontFamily: 'Fredoka'}}>
                Menaxho Detyrat
              </h1>
              <p className="text-white/90">
                Cakto kuize dhe ndjek përparimin e nxënësve
              </p>
            </div>
            <Button 
              size="lg"
              variant="secondary"
              onClick={() => setShowCreateForm(true)}
            >
              <Plus className="w-5 h-5 mr-2" />
              Cakto Detyrë të Re
            </Button>
          </div>
        </div>
      </div>

      <div className="container mx-auto px-4 py-8">
        {/* Create Assignment Form */}
        {showCreateForm && (
          <Card className="mb-8 border-4 border-indigo-200">
            <CardHeader>
              <CardTitle>Cakto Detyrë të Re 📝</CardTitle>
              <CardDescription>
                Zgjidh kuizin dhe klasën për detyrën e re
              </CardDescription>
            </CardHeader>
            <CardContent className="space-y-4">
              <div>
                <label className="block text-sm font-semibold mb-2">Titulli i Detyrës</label>
                <input
                  type="text"
                  placeholder="p.sh. Detyra Javore - Matematikë"
                  value={formData.title}
                  onChange={(e) => setFormData({...formData, title: e.target.value})}
                  className="w-full px-4 py-2 border-2 border-gray-200 rounded-lg focus:border-indigo-500 focus:outline-none"
                />
              </div>

              <div>
                <label className="block text-sm font-semibold mb-2">Përshkrim (opsional)</label>
                <textarea
                  placeholder="Shpjego detyrën..."
                  value={formData.description}
                  onChange={(e) => setFormData({...formData, description: e.target.value})}
                  className="w-full px-4 py-2 border-2 border-gray-200 rounded-lg focus:border-indigo-500 focus:outline-none"
                  rows="3"
                />
              </div>

              <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
                <div>
                  <label className="block text-sm font-semibold mb-2">Mosha e Nxënësve</label>
                  <select
                    value={formData.age_group}
                    onChange={(e) => setFormData({...formData, age_group: e.target.value, quiz_id: ""})}
                    className="w-full px-4 py-2 border-2 border-gray-200 rounded-lg focus:border-indigo-500 focus:outline-none"
                  >
                    <option value="">Zgjidh moshën...</option>
                    <option value="3-5">3-5 vjeç (Çerdhe)</option>
                    <option value="6-10">6-10 vjeç (Fillore)</option>
                    <option value="11-14">11-14 vjeç (E mesme e ulët)</option>
                    <option value="15-18">15-18+ vjeç (E mesme e lartë)</option>
                  </select>
                </div>

                <div>
                  <label className="block text-sm font-semibold mb-2">Klasa</label>
                  <select
                    value={formData.class_id}
                    onChange={(e) => setFormData({...formData, class_id: e.target.value})}
                    className="w-full px-4 py-2 border-2 border-gray-200 rounded-lg focus:border-indigo-500 focus:outline-none"
                  >
                    <option value="">Zgjidh klasën...</option>
                    {classes.map(cls => (
                      <option key={cls.id} value={cls.id}>{cls.name}</option>
                    ))}
                  </select>
                </div>
              </div>

              <div>
                <label className="block text-sm font-semibold mb-2">
                  Zgjidh Kuizin {formData.age_group && `(${filteredQuizzes.length} kuize disponibël)`}
                </label>
                {!formData.age_group ? (
                  <div className="p-4 bg-yellow-50 border-2 border-yellow-200 rounded-lg text-center">
                    <p className="text-yellow-700">👆 Zgjidh moshën e nxënësve së pari</p>
                  </div>
                ) : (
                  <div className="max-h-64 overflow-y-auto border-2 border-gray-200 rounded-lg">
                    {filteredQuizzes.slice(0, 20).map(quiz => (
                      <div
                        key={quiz.id || quiz.quiz_id}
                        onClick={() => setFormData({...formData, quiz_id: quiz.id || quiz.quiz_id})}
                        className={`p-3 cursor-pointer hover:bg-indigo-50 border-b ${
                          formData.quiz_id === (quiz.id || quiz.quiz_id) ? 'bg-indigo-100 border-l-4 border-l-indigo-600' : ''
                        }`}
                      >
                        <div className="font-semibold">{quiz.title_sq}</div>
                        <div className="text-sm text-gray-600 flex items-center gap-2 mt-1">
                          <span className="px-2 py-0.5 bg-gray-100 rounded text-xs">
                            {quiz.difficulty}
                          </span>
                          <span>{quiz.questions?.length || 0} pyetje</span>
                        </div>
                      </div>
                    ))}
                  </div>
                )}
              </div>

              <div>
                <label className="block text-sm font-semibold mb-2">Afati i Dorëzimit</label>
                <input
                  type="date"
                  value={formData.due_date}
                  onChange={(e) => setFormData({...formData, due_date: e.target.value})}
                  min={new Date().toISOString().split('T')[0]}
                  className="w-full px-4 py-2 border-2 border-gray-200 rounded-lg focus:border-indigo-500 focus:outline-none"
                />
              </div>

              <div className="flex gap-3 pt-4">
                <Button 
                  onClick={handleCreateAssignment}
                  className="flex-1 bg-gradient-to-r from-indigo-600 to-purple-600"
                  size="lg"
                >
                  <Award className="w-5 h-5 mr-2" />
                  Cakto Detyrën
                </Button>
                <Button 
                  onClick={() => setShowCreateForm(false)}
                  variant="outline"
                  size="lg"
                >
                  Anulo
                </Button>
              </div>
            </CardContent>
          </Card>
        )}

        {/* Stats */}
        <div className="grid grid-cols-1 md:grid-cols-4 gap-6 mb-8">
          <Card>
            <CardContent className="pt-6">
              <div className="flex items-center justify-between">
                <div>
                  <div className="text-3xl font-bold text-indigo-600">{assignments.length}</div>
                  <div className="text-sm text-gray-600 mt-1">Detyra Aktive</div>
                </div>
                <Award className="w-10 h-10 text-indigo-600 opacity-50" />
              </div>
            </CardContent>
          </Card>

          <Card>
            <CardContent className="pt-6">
              <div className="flex items-center justify-between">
                <div>
                  <div className="text-3xl font-bold text-green-600">
                    {availableQuizzes.length}
                  </div>
                  <div className="text-sm text-gray-600 mt-1">Kuize Disponibël</div>
                </div>
                <BookOpen className="w-10 h-10 text-green-600 opacity-50" />
              </div>
            </CardContent>
          </Card>

          <Card>
            <CardContent className="pt-6">
              <div className="flex items-center justify-between">
                <div>
                  <div className="text-3xl font-bold text-blue-600">{classes.length}</div>
                  <div className="text-sm text-gray-600 mt-1">Klasa</div>
                </div>
                <Users className="w-10 h-10 text-blue-600 opacity-50" />
              </div>
            </CardContent>
          </Card>

          <Card>
            <CardContent className="pt-6">
              <div className="flex items-center justify-between">
                <div>
                  <div className="text-3xl font-bold text-purple-600">85%</div>
                  <div className="text-sm text-gray-600 mt-1">Mesatarja</div>
                </div>
                <Target className="w-10 h-10 text-purple-600 opacity-50" />
              </div>
            </CardContent>
          </Card>
        </div>

        {/* Assignments List */}
        <div>
          <h2 className="text-2xl font-bold mb-4">Detyrat e Caktuara</h2>
          
          {assignments.length === 0 ? (
            <Card className="border-2 border-dashed border-gray-300">
              <CardContent className="pt-16 pb-16 text-center">
                <div className="text-6xl mb-4">📚</div>
                <h3 className="text-xl font-bold mb-2">Asnjë detyrë ende</h3>
                <p className="text-gray-600 mb-6">
                  Kliko butonin "Cakto Detyrë të Re" për të filluar
                </p>
                <Button onClick={() => setShowCreateForm(true)}>
                  <Plus className="w-5 h-5 mr-2" />
                  Cakto Detyrë të Parë
                </Button>
              </CardContent>
            </Card>
          ) : (
            <div className="space-y-4">
              {assignments.map(assignment => (
                <Card key={assignment.id} className="hover:shadow-lg transition">
                  <CardContent className="pt-6">
                    <div className="flex items-start justify-between">
                      <div className="flex-1">
                        <div className="flex items-center gap-3 mb-2">
                          <Award className="w-6 h-6 text-indigo-600" />
                          <h3 className="text-xl font-bold">{assignment.title}</h3>
                          <span className="px-3 py-1 bg-green-100 text-green-700 rounded-full text-sm font-semibold">
                            Aktive
                          </span>
                        </div>
                        <div className="space-y-2 ml-9">
                          <div className="flex items-center gap-2 text-gray-600">
                            <BookOpen className="w-4 h-4" />
                            <span>Kuizi: {assignment.quiz_name}</span>
                          </div>
                          <div className="flex items-center gap-2 text-gray-600">
                            <Users className="w-4 h-4" />
                            <span>{assignment.class_name}</span>
                          </div>
                          <div className="flex items-center gap-2 text-gray-600">
                            <Calendar className="w-4 h-4" />
                            <span>Afati: {assignment.due_date}</span>
                          </div>
                        </div>
                      </div>
                      <div className="text-right">
                        <div className="text-3xl font-bold text-indigo-600 mb-1">
                          {assignment.completed}/{assignment.total}
                        </div>
                        <div className="text-sm text-gray-600">të plotësuar</div>
                        <div className="mt-3">
                          <div className="w-32 bg-gray-200 rounded-full h-2">
                            <div 
                              className="bg-indigo-600 h-2 rounded-full"
                              style={{width: `${(assignment.completed / assignment.total) * 100}%`}}
                            ></div>
                          </div>
                        </div>
                      </div>
                    </div>
                  </CardContent>
                </Card>
              ))}
            </div>
          )}
        </div>
      </div>
    </div>
  );
}
