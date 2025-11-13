import { useState, useEffect } from "react";
import { useNavigate } from "react-router-dom";
import axios from "axios";
import { API } from "../App";
import { Button } from "../components/ui/button";
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from "../components/ui/card";
import { Tabs, TabsContent, TabsList, TabsTrigger } from "../components/ui/tabs";
import { ArrowLeft, BookOpen, Clock, Target } from "lucide-react";
import { toast } from "sonner";

export default function CurriculumView() {
  const navigate = useNavigate();
  
  // Get teacher's grade level from localStorage or URL params
  const getInitialGrade = () => {
    const userRole = localStorage.getItem('userRole');
    
    // If teacher, get their grade from stored data
    if (userRole === 'teacher') {
      // Try to get from stored teacher data
      const teacherData = localStorage.getItem('albot_teacher');
      if (teacherData) {
        try {
          const teacher = JSON.parse(teacherData);
          // Extract grade from class_id (e.g., "class-2a-teuta" → 2)
          if (teacher.class_id) {
            const match = teacher.class_id.match(/class-(\d+)/);
            if (match) {
              return parseInt(match[1]);
            }
          }
        } catch (e) {
          console.error('Failed to parse teacher data:', e);
        }
      }
    }
    
    return 2; // Default to Grade 2 (most common for elementary)
  };
  
  const [grade, setGrade] = useState(getInitialGrade());
  const [curriculum, setCurriculum] = useState({});
  const [hours, setHours] = useState(null);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    loadCurriculum();
  }, [grade]);

  const loadCurriculum = async () => {
    try {
      const [curriculumRes, hoursRes] = await Promise.all([
        axios.get(`${API}/school/curriculum`, { params: { grade } }),
        axios.get(`${API}/school/curriculum/hours/${grade}`)
      ]);
      
      // Group by subject
      const grouped = {};
      curriculumRes.data.forEach(unit => {
        if (!grouped[unit.subject_id]) {
          grouped[unit.subject_id] = [];
        }
        grouped[unit.subject_id].push(unit);
      });
      
      setCurriculum(grouped);
      setHours(hoursRes.data);
    } catch (error) {
      console.error(error);
      toast.error("Gabim në ngarkimin e kurrikulës");
    }
    setLoading(false);
  };

  const subjectNames = {
    math: { sq: "Matematikë", en: "Mathematics", color: "from-blue-400 to-blue-600" },
    science: { sq: "Shkencë Natyrore", en: "Science", color: "from-green-400 to-green-600" },
    albanian: { sq: "Gjuhë Shqipe", en: "Albanian Language", color: "from-purple-400 to-purple-600" }
  };

  if (loading) {
    return (
      <div className="min-h-screen flex items-center justify-center">
        <div className="animate-spin w-12 h-12 border-4 border-blue-500 border-t-transparent rounded-full"></div>
      </div>
    );
  }

  return (
    <div className="min-h-screen bg-gradient-to-br from-slate-50 via-blue-50 to-indigo-50">
      {/* Header */}
      <div className="bg-white border-b">
        <div className="container mx-auto px-4 py-6">
          <div className="flex items-center gap-4">
            <Button variant="ghost" onClick={() => navigate(-1)}>
              <ArrowLeft className="w-5 h-5" />
            </Button>
            <div>
              <h1 className="text-3xl font-bold" style={{fontFamily: 'Fredoka'}}>
                Kurrikula Zyrtare
              </h1>
              <p className="text-gray-600 mt-1">Ministria e Arsimit dhe Sportit</p>
            </div>
          </div>
        </div>
      </div>

      <div className="container mx-auto px-4 py-8">
        {/* Grade Selector - Now includes all grades 1-9 */}
        <div className="mb-8">
          <label className="block text-sm font-semibold mb-2">Zgjidh Klasën:</label>
          <div className="flex gap-2 flex-wrap">
            {[1, 2, 3, 4, 5, 6, 7, 8, 9].map(g => (
              <Button
                key={g}
                variant={grade === g ? "default" : "outline"}
                onClick={() => setGrade(g)}
                className={grade === g ? "bg-blue-600 hover:bg-blue-700" : ""}
              >
                Klasa {g}
              </Button>
            ))}
          </div>
        </div>

        {/* Weekly Hours */}
        {hours && (
          <Card className="mb-8">
            <CardHeader>
              <CardTitle className="flex items-center gap-2">
                <Clock className="w-5 h-5" />
                Orari Javor - Klasa {grade}
              </CardTitle>
              <CardDescription>Sipas MASR 2024-2025</CardDescription>
            </CardHeader>
            <CardContent>
              <div className="grid grid-cols-2 md:grid-cols-3 lg:grid-cols-4 gap-4">
                {Object.entries(hours.hours).map(([subject, hrs]) => (
                  <div key={subject} className="p-4 border rounded-lg">
                    <div className="text-2xl font-bold text-blue-600">{hrs}</div>
                    <div className="text-sm text-gray-600 capitalize">{subject.replace('_', ' ')}</div>
                  </div>
                ))}
              </div>
              <div className="mt-4 pt-4 border-t">
                <div className="text-lg font-semibold">
                  Total: {hours.total_hours} orë/javë
                </div>
              </div>
            </CardContent>
          </Card>
        )}

        {/* Curriculum by Subject */}
        {Object.keys(curriculum).length === 0 ? (
          <Card>
            <CardContent className="p-12 text-center">
              <p className="text-gray-500">
                Kurrikula për Klasën {grade} nuk është e disponueshme ende.
              </p>
            </CardContent>
          </Card>
        ) : (
          <Tabs defaultValue="math" className="w-full">
            <TabsList className="grid w-full grid-cols-3">
              <TabsTrigger value="math">Matematikë</TabsTrigger>
              <TabsTrigger value="science">Shkencë</TabsTrigger>
              <TabsTrigger value="albanian">Gjuhë Shqipe</TabsTrigger>
            </TabsList>

            {Object.entries(curriculum).map(([subjectId, units]) => (
              <TabsContent key={subjectId} value={subjectId}>
              <div className="space-y-6">
                {units.map((unit, index) => (
                  <Card key={unit.id}>
                    <CardHeader>
                      <div className="flex items-start justify-between">
                        <div>
                          <CardTitle className="flex items-center gap-2">
                            <span className={`inline-flex items-center justify-center w-8 h-8 rounded-full bg-gradient-to-r ${subjectNames[subjectId].color} text-white font-bold text-sm`}>
                              {unit.unit_number}
                            </span>
                            {unit.name_sq}
                          </CardTitle>
                          <CardDescription className="mt-2">
                            {unit.description_sq}
                          </CardDescription>
                        </div>
                        <div className="text-right">
                          <div className="text-sm text-gray-600">
                            {unit.weeks} javë × {unit.hours_per_week} orë
                          </div>
                        </div>
                      </div>
                    </CardHeader>
                    <CardContent>
                      {/* Topics */}
                      <div className="mb-4">
                        <h4 className="font-semibold mb-2 flex items-center gap-2">
                          <BookOpen className="w-4 h-4" />
                          Temat:
                        </h4>
                        <ul className="list-disc list-inside space-y-1 text-gray-700">
                          {unit.topics.map((topic, i) => (
                            <li key={i}>{topic}</li>
                          ))}
                        </ul>
                      </div>

                      {/* Learning Objectives */}
                      {unit.learning_objectives_sq && unit.learning_objectives_sq.length > 0 && (
                        <div>
                          <h4 className="font-semibold mb-2 flex items-center gap-2">
                            <Target className="w-4 h-4" />
                            Objektivat:
                          </h4>
                          <ul className="list-disc list-inside space-y-1 text-gray-700">
                            {unit.learning_objectives_sq.map((obj, i) => (
                              <li key={i}>{obj}</li>
                            ))}
                          </ul>
                        </div>
                      )}
                    </CardContent>
                  </Card>
                ))}
              </div>
            </TabsContent>
          ))}
        </Tabs>
        )}
      </div>
    </div>
  );
}