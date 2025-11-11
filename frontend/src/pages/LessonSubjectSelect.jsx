import { useState } from "react";
import { useNavigate } from "react-router-dom";
import { Card, CardContent } from "../components/ui/card";
import { Button } from "../components/ui/button";
import { ArrowLeft, BookOpen } from "lucide-react";

const subjects = [
  {
    id: "math",
    name_sq: "Matematikë",
    emoji: "🔢",
    color: "from-blue-500 to-purple-500",
    grade: 2
  },
  {
    id: "albanian",
    name_sq: "Gjuhë Shqipe",
    emoji: "📖",
    color: "from-green-500 to-teal-500",
    grade: 2
  },
  {
    id: "science",
    name_sq: "Shkencë",
    emoji: "🔬",
    color: "from-orange-500 to-red-500",
    grade: 2
  }
];

export default function LessonSubjectSelect() {
  const navigate = useNavigate();

  return (
    <div className="min-h-screen bg-gradient-to-br from-blue-50 via-purple-50 to-pink-50">
      {/* Header */}
      <div className="bg-white shadow-sm border-b sticky top-0 z-10">
        <div className="max-w-7xl mx-auto px-4 py-4">
          <div className="flex items-center justify-between">
            <div className="flex items-center gap-4">
              <Button
                variant="ghost"
                size="sm"
                onClick={() => navigate(-1)}
                className="flex items-center gap-2"
              >
                <ArrowLeft className="w-4 h-4" />
                Kthehu Mbrapa
              </Button>
              <div className="flex items-center gap-2">
                <BookOpen className="w-6 h-6 text-blue-600" />
                <h1 className="text-2xl font-bold">Zgjidh Lëndën</h1>
              </div>
            </div>
          </div>
        </div>
      </div>

      <div className="max-w-6xl mx-auto px-4 py-8">
        <div className="text-center mb-8">
          <h2 className="text-3xl font-bold mb-2">Mësimet Interaktive</h2>
          <p className="text-gray-600">Zgjidh lëndën për të filluar mësimin</p>
        </div>

        <div className="grid grid-cols-1 md:grid-cols-3 gap-6">
          {subjects.map((subject) => (
            <Card
              key={subject.id}
              className="cursor-pointer hover:shadow-xl transition-all transform hover:scale-105"
              onClick={() => navigate(`/lessons?subject=${subject.id}&grade=${subject.grade}`)}
            >
              <CardContent className={`p-8 bg-gradient-to-br ${subject.color} text-white`}>
                <div className="text-center">
                  <div className="text-7xl mb-4">{subject.emoji}</div>
                  <h3 className="text-2xl font-bold mb-2">{subject.name_sq}</h3>
                  <p className="text-white/90 text-sm">Klasa {subject.grade}</p>
                  <div className="mt-4 bg-white/20 backdrop-blur-sm rounded-lg px-4 py-2">
                    <p className="text-sm font-medium">Klik për të filluar</p>
                  </div>
                </div>
              </CardContent>
            </Card>
          ))}
        </div>

        <div className="mt-12 text-center">
          <Card className="bg-white/80 backdrop-blur-sm">
            <CardContent className="p-8">
              <h3 className="text-xl font-bold mb-4">🎯 Si Funksionojnë Mësimet?</h3>
              <div className="grid grid-cols-1 md:grid-cols-3 gap-6 text-left">
                <div>
                  <div className="text-4xl mb-2">1️⃣</div>
                  <h4 className="font-bold mb-1">Mëso</h4>
                  <p className="text-sm text-gray-600">Shpjegime të qarta me vizualizime</p>
                </div>
                <div>
                  <div className="text-4xl mb-2">2️⃣</div>
                  <h4 className="font-bold mb-1">Praktiko</h4>
                  <p className="text-sm text-gray-600">Pyetje interaktive për të testuar njohuritë</p>
                </div>
                <div>
                  <div className="text-4xl mb-2">3️⃣</div>
                  <h4 className="font-bold mb-1">Përfundo</h4>
                  <p className="text-sm text-gray-600">Fitoni monedha dhe shikoni progresin</p>
                </div>
              </div>
            </CardContent>
          </Card>
        </div>
      </div>
    </div>
  );
}
