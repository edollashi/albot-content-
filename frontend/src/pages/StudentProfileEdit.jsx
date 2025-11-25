import { useState, useEffect } from 'react';
import { useSearchParams, useNavigate } from 'react-router-dom';
import { Card, CardContent, CardHeader, CardTitle } from '../components/ui/card';
import { Button } from '../components/ui/button';
import { ArrowLeft, Save, User } from 'lucide-react';
import { toast } from 'sonner';

const BACKEND_URL = process.env.REACT_APP_BACKEND_URL || "https://learning-platform-23.preview.emergentagent.com";

export default function StudentProfileEdit() {
  const [searchParams] = useSearchParams();
  const navigate = useNavigate();
  const studentId = searchParams.get('studentId');
  
  const [student, setStudent] = useState(null);
  const [gender, setGender] = useState('male');
  const [loading, setLoading] = useState(true);
  const [saving, setSaving] = useState(false);

  useEffect(() => {
    if (studentId) {
      loadStudent();
    }
  }, [studentId]);

  const loadStudent = async () => {
    try {
      const response = await fetch(`${BACKEND_URL}/api/attendance-grades/users/${studentId}`);
      if (response.ok) {
        const data = await response.json();
        setStudent(data);
        setGender(data.gender || 'male');
      }
      setLoading(false);
    } catch (error) {
      console.error('Error loading student:', error);
      toast.error('Gabim në ngarkimin e të dhënave');
      setLoading(false);
    }
  };

  const handleSave = async () => {
    setSaving(true);
    try {
      const response = await fetch(`${BACKEND_URL}/api/users/${studentId}/update`, {
        method: 'PATCH',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ gender })
      });

      if (response.ok) {
        toast.success('✅ Profili u përditësua!');
        setTimeout(() => {
          navigate(`/student/dashboard?studentId=${studentId}&refresh=true`);
        }, 1000);
      } else {
        toast.error('Gabim në ruajtje');
      }
    } catch (error) {
      console.error('Error saving:', error);
      toast.error('Gabim në ruajtje');
    } finally {
      setSaving(false);
    }
  };

  if (loading) {
    return (
      <div className="min-h-screen bg-gradient-to-b from-blue-50 to-purple-50 flex items-center justify-center">
        <div className="text-2xl">Duke ngarkuar...</div>
      </div>
    );
  }

  return (
    <div className="min-h-screen bg-gradient-to-br from-purple-100 via-pink-100 to-blue-100 p-8">
      <div className="max-w-2xl mx-auto">
        {/* Back button */}
        <Button
          variant="ghost"
          onClick={() => navigate(-1)}
          className="mb-4 flex items-center gap-2"
        >
          <ArrowLeft className="w-5 h-5" />
          Kthehu
        </Button>

        <Card className="shadow-2xl">
          <CardHeader className="bg-gradient-to-r from-purple-500 to-pink-500 text-white">
            <CardTitle className="text-3xl flex items-center gap-3">
              <User className="w-8 h-8" />
              Ndrysho Profilin
            </CardTitle>
          </CardHeader>

          <CardContent className="p-8">
            {/* Student info */}
            <div className="mb-8 text-center">
              <div className="text-6xl mb-4">
                {gender === 'female' ? '👩‍🎓' : '👨‍🎓'}
              </div>
              <h2 className="text-2xl font-bold">
                {student?.first_name} {student?.last_name}
              </h2>
              <p className="text-gray-600">Klasa {student?.grade || '2'}</p>
            </div>

            {/* Gender selection */}
            <div className="mb-8">
              <label className="block text-lg font-semibold mb-4">
                Gjinia e Nxënësit:
              </label>
              
              <div className="grid grid-cols-2 gap-4">
                {/* Male option */}
                <button
                  onClick={() => setGender('male')}
                  className={`p-6 rounded-2xl border-4 transition-all transform hover:scale-105 ${
                    gender === 'male'
                      ? 'border-blue-500 bg-blue-50 shadow-xl'
                      : 'border-gray-300 bg-white hover:border-blue-300'
                  }`}
                >
                  <div className="text-6xl mb-2">👨‍🎓</div>
                  <div className="text-xl font-bold">Djalë</div>
                </button>

                {/* Female option */}
                <button
                  onClick={() => setGender('female')}
                  className={`p-6 rounded-2xl border-4 transition-all transform hover:scale-105 ${
                    gender === 'female'
                      ? 'border-pink-500 bg-pink-50 shadow-xl'
                      : 'border-gray-300 bg-white hover:border-pink-300'
                  }`}
                >
                  <div className="text-6xl mb-2">👩‍🎓</div>
                  <div className="text-xl font-bold">Vajzë</div>
                </button>
              </div>
            </div>

            {/* Preview */}
            <div className="mb-8 p-6 bg-gradient-to-br from-purple-50 to-pink-50 rounded-xl border-2 border-purple-200">
              <div className="text-center">
                <p className="text-sm text-gray-600 mb-2">Pamja në Dashboard:</p>
                <div className="inline-flex items-center gap-4 bg-white rounded-full px-6 py-3 shadow-lg">
                  <div className="w-16 h-16 bg-gradient-to-br from-purple-400 to-pink-400 rounded-full flex items-center justify-center border-4 border-yellow-300">
                    <div className="text-4xl">
                      {gender === 'female' ? '👩‍🎓' : '👨‍🎓'}
                    </div>
                  </div>
                  <div className="text-left">
                    <div className="font-bold text-lg">
                      {student?.first_name} {student?.last_name}
                    </div>
                    <div className="text-sm text-gray-600">Niveli 1</div>
                  </div>
                </div>
              </div>
            </div>

            {/* Save button */}
            <Button
              onClick={handleSave}
              disabled={saving}
              size="lg"
              className="w-full py-6 text-xl font-bold bg-gradient-to-r from-green-500 to-emerald-600 hover:from-green-600 hover:to-emerald-700"
            >
              <Save className="w-6 h-6 mr-2" />
              {saving ? 'Duke ruajtur...' : 'Ruaj Ndryshimet'}
            </Button>
          </CardContent>
        </Card>
      </div>
    </div>
  );
}
