import { useState, useEffect } from "react";
import { useNavigate, useParams } from "react-router-dom";
import axios from "axios";
import { API } from "../App";
import { Button } from "../components/ui/button";
import { Card, CardContent, CardHeader, CardTitle } from "../components/ui/card";
import { ArrowLeft, Calendar, Clock, RefreshCw } from "lucide-react";
import { toast } from "sonner";

const DAY_NAMES = ["E Hënë", "E Martë", "E Mërkurë", "E Enjte", "E Premte"];

export default function TimetableView() {
  const navigate = useNavigate();
  const { classId } = useParams();
  const [timetable, setTimetable] = useState(null);
  const [classData, setClassData] = useState(null);
  const [loading, setLoading] = useState(true);
  const [generating, setGenerating] = useState(false);

  useEffect(() => {
    loadTimetable();
    loadClassData();
  }, [classId]);

  const loadClassData = async () => {
    try {
      const response = await axios.get(`${API}/school/classes/${classId}`);
      setClassData(response.data);
    } catch (error) {
      console.error(error);
    }
  };

  const loadTimetable = async () => {
    try {
      const response = await axios.get(`${API}/school/timetable`, {
        params: { class_id: classId }
      });
      
      if (response.data.length === 0) {
        setTimetable(null);
      } else {
        // Group by day
        const grouped = {};
        response.data.forEach(entry => {
          if (!grouped[entry.day_of_week]) {
            grouped[entry.day_of_week] = [];
          }
          grouped[entry.day_of_week].push(entry);
        });
        setTimetable(grouped);
      }
    } catch (error) {
      console.error(error);
      setTimetable(null);
    }
    setLoading(false);
  };

  const generateTimetable = async () => {
    if (!classData) return;
    
    setGenerating(true);
    try {
      await axios.post(`${API}/generate-timetable/${classId}`, null, {
        params: { grade: classData.grade }
      });
      toast.success("Orari u gjenerua me sukses!");
      await loadTimetable();
    } catch (error) {
      console.error(error);
      toast.error("Gabim në gjenerimin e orarit");
    }
    setGenerating(false);
  };

  const getSubjectName = (subjectId) => {
    const names = {
      "math": "Matematikë",
      "albanian": "Gjuha Shqipe",
      "science": "Shkenca",
      "history": "Histori",
      "geography": "Gjeografi",
      "english": "Anglisht",
      "art": "Art",
      "physical_education": "Edukim Fizik",
      "music": "Muzikë"
    };
    return names[subjectId] || subjectId;
  };

  if (loading) {
    return (
      <div className="min-h-screen flex items-center justify-center">
        <div className="animate-spin w-12 h-12 border-4 border-blue-500 border-t-transparent rounded-full"></div>
      </div>
    );
  }

  return (
    <div className="min-h-screen bg-gradient-to-br from-blue-50 via-indigo-50 to-purple-50">
      {/* Header */}
      <div className="bg-white border-b sticky top-0 z-50">
        <div className="container mx-auto px-4 py-4">
          <div className="flex items-center justify-between">
            <div className="flex items-center gap-4">
              <Button
                variant="ghost"
                onClick={() => navigate(-1)}
                className="flex items-center gap-2"
              >
                <ArrowLeft className="w-5 h-5" />
                Prapa
              </Button>
              <div>
                <h1 className="text-2xl font-bold" style={{fontFamily: 'Fredoka'}}>
                  Orari Mësimor
                </h1>
                {classData && (
                  <p className="text-gray-600">
                    Klasa {classData.grade}{classData.section} - {classData.academic_year}
                  </p>
                )}
              </div>
            </div>
            
            <Button
              onClick={generateTimetable}
              disabled={generating}
              className="flex items-center gap-2"
            >
              <RefreshCw className={`w-4 h-4 ${generating ? 'animate-spin' : ''}`} />
              {generating ? 'Duke Gjeneruar...' : 'Gjenero Orar'}
            </Button>
          </div>
        </div>
      </div>

      <div className="container mx-auto px-4 py-8">
        {!timetable ? (
          <Card className="text-center py-12">
            <CardContent>
              <Calendar className="w-16 h-16 mx-auto text-gray-400 mb-4" />
              <h3 className="text-xl font-semibold mb-2">Nuk ka orar të gjeneruar</h3>
              <p className="text-gray-600 mb-6">
                Kliko butonin "Gjenero Orar" për të krijuar një orar automatik për këtë klasë.
              </p>
              <Button onClick={generateTimetable} disabled={generating}>
                <Calendar className="w-4 h-4 mr-2" />
                Gjenero Orar Tani
              </Button>
            </CardContent>
          </Card>
        ) : (
          <>
            {/* Info Card */}
            <Card className="mb-6 bg-gradient-to-r from-blue-500 to-indigo-600 text-white">
              <CardContent className="py-6">
                <div className="flex items-center gap-4">
                  <Clock className="w-12 h-12" />
                  <div>
                    <h3 className="text-xl font-bold mb-1">Orari TTRock (UK Style)</h3>
                    <p className="text-blue-100">
                      Form Time: 08:15-08:40 | Pushim: 10:40-11:00 | Drekë: 12:00-13:00
                    </p>
                  </div>
                </div>
              </CardContent>
            </Card>

            {/* Timetable Grid */}
            <div className="grid grid-cols-1 lg:grid-cols-5 gap-4">
              {[0, 1, 2, 3, 4].map(day => (
                <Card key={day} className="overflow-hidden">
                  <CardHeader className="bg-gradient-to-r from-blue-500 to-indigo-600 text-white py-3">
                    <CardTitle className="text-center text-lg">
                      {DAY_NAMES[day]}
                    </CardTitle>
                  </CardHeader>
                  <CardContent className="p-0">
                    {timetable[day] ? (
                      timetable[day]
                        .sort((a, b) => a.period - b.period)
                        .map((entry, idx) => (
                          <div
                            key={idx}
                            className="border-b last:border-b-0 p-3 hover:bg-blue-50 transition"
                          >
                            <div className="text-xs text-gray-600 mb-1">
                              {entry.time_start} - {entry.time_end}
                            </div>
                            <div className="font-semibold text-sm">
                              {getSubjectName(entry.subject_id)}
                            </div>
                          </div>
                        ))
                    ) : (
                      <div className="p-4 text-center text-gray-400">
                        Nuk ka orë
                      </div>
                    )}
                  </CardContent>
                </Card>
              ))}
            </div>

            {/* Legend */}
            <Card className="mt-6">
              <CardHeader>
                <CardTitle className="text-lg">Struktura e Ditës</CardTitle>
              </CardHeader>
              <CardContent>
                <div className="grid grid-cols-2 md:grid-cols-3 gap-4 text-sm">
                  <div>
                    <div className="font-semibold text-blue-600">08:15 - 08:40</div>
                    <div className="text-gray-600">Form Time (Regjistrimi)</div>
                  </div>
                  <div>
                    <div className="font-semibold text-green-600">08:40 - 09:40</div>
                    <div className="text-gray-600">Periudha 1</div>
                  </div>
                  <div>
                    <div className="font-semibold text-green-600">09:40 - 10:40</div>
                    <div className="text-gray-600">Periudha 2</div>
                  </div>
                  <div>
                    <div className="font-semibold text-orange-600">10:40 - 11:00</div>
                    <div className="text-gray-600">Pushim (20 min)</div>
                  </div>
                  <div>
                    <div className="font-semibold text-green-600">11:00 - 12:00</div>
                    <div className="text-gray-600">Periudha 3</div>
                  </div>
                  <div>
                    <div className="font-semibold text-orange-600">12:00 - 13:00</div>
                    <div className="text-gray-600">Drekë (60 min)</div>
                  </div>
                  <div>
                    <div className="font-semibold text-green-600">13:00 - 13:30</div>
                    <div className="text-gray-600">Periudha 4</div>
                  </div>
                  <div>
                    <div className="font-semibold text-green-600">13:30 - 14:30</div>
                    <div className="text-gray-600">Periudha 5</div>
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
