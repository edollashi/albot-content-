import { useState } from "react";
import { useNavigate } from "react-router-dom";
import { Button } from "../components/ui/button";
import { Input } from "../components/ui/input";
import { Label } from "../components/ui/label";
import { Select, SelectContent, SelectItem, SelectTrigger, SelectValue } from "../components/ui/select";
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from "../components/ui/card";
import axios from "axios";
import { API } from "../App";
import { ArrowLeft, GraduationCap } from "lucide-react";
import { toast } from "sonner";

export default function StudentRegister() {
  const navigate = useNavigate();
  const [name, setName] = useState("");
  const [ageGroup, setAgeGroup] = useState("");
  const [language, setLanguage] = useState("sq");
  const [loading, setLoading] = useState(false);

  const handleRegister = async () => {
    if (!name || !ageGroup) {
      toast.error(language === "sq" ? "Plotëso të gjitha fushat!" : "Fill all fields!");
      return;
    }

    setLoading(true);
    try {
      const response = await axios.post(`${API}/users`, {
        name,
        age_group: ageGroup,
        language
      });
      
      localStorage.setItem("albot_user", JSON.stringify(response.data));
      localStorage.setItem("albot_role", "student");
      toast.success(language === "sq" ? "Mirë se vini!" : "Welcome!");
      navigate("/subjects");
    } catch (error) {
      console.error(error);
      toast.error(language === "sq" ? "Gabim në sistem" : "System error");
    }
    setLoading(false);
  };

  return (
    <div className="min-h-screen bg-gradient-to-br from-blue-50 via-indigo-50 to-purple-50 flex items-center justify-center p-4">
      <Card className="w-full max-w-md shadow-2xl">
        <CardHeader className="text-center">
          <div className="flex justify-center mb-4">
            <div className="w-16 h-16 bg-gradient-to-br from-blue-500 to-blue-700 rounded-2xl flex items-center justify-center shadow-lg">
              <GraduationCap className="w-9 h-9 text-white" />
            </div>
          </div>
          <CardTitle className="text-2xl" style={{fontFamily: 'Fredoka'}}>Regjistrohu si Student</CardTitle>
          <CardDescription>Fillo aventurën tënde mësimore me ALBOT EDU</CardDescription>
        </CardHeader>
        <CardContent className="space-y-4">
          <div>
            <Label htmlFor="name" className="text-base font-semibold">Emri</Label>
            <Input
              id="name"
              data-testid="name-input"
              placeholder="Shkruaj emrin tënd..."
              value={name}
              onChange={(e) => setName(e.target.value)}
              className="mt-2 h-12 text-base"
            />
          </div>

          <div>
            <Label htmlFor="age-group" className="text-base font-semibold">Mosha</Label>
            <Select onValueChange={setAgeGroup} value={ageGroup}>
              <SelectTrigger data-testid="age-select" className="mt-2 h-12 text-base">
                <SelectValue placeholder="Zgjidh moshën..." />
              </SelectTrigger>
              <SelectContent>
                <SelectItem value="3-5">3-5 vjeç (Çerdhe)</SelectItem>
                <SelectItem value="6-10">6-10 vjeç (Fillore)</SelectItem>
                <SelectItem value="11-14">11-14 vjeç (E mesme e ulët)</SelectItem>
                <SelectItem value="15-18">15-18+ vjeç (E mesme e lartë)</SelectItem>
              </SelectContent>
            </Select>
          </div>

          <div>
            <Label className="text-base font-semibold">Gjuha</Label>
            <div className="flex gap-2 mt-2">
              <Button
                type="button"
                variant={language === "sq" ? "default" : "outline"}
                onClick={() => setLanguage("sq")}
                className="flex-1"
              >
                🇦🇱 Shqip
              </Button>
              <Button
                type="button"
                variant={language === "en" ? "default" : "outline"}
                onClick={() => setLanguage("en")}
                className="flex-1"
              >
                🇬🇧 English
              </Button>
            </div>
          </div>

          <Button
            data-testid="register-btn"
            onClick={handleRegister}
            disabled={loading}
            className="w-full h-12 text-base font-bold bg-gradient-to-r from-blue-500 to-purple-500 hover:from-blue-600 hover:to-purple-600 text-white"
          >
            {loading ? "Duke u regjistruar..." : "Regjistrohu"}
          </Button>

          <Button
            variant="ghost"
            onClick={() => navigate("/")}
            className="w-full"
          >
            <ArrowLeft className="w-4 h-4 mr-2" />
            Kthehu
          </Button>
        </CardContent>
      </Card>
    </div>
  );
}