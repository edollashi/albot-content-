import { useState, useEffect } from 'react';
import { useNavigate } from 'react-router-dom';
import { ArrowLeft, Download, Printer, Copy, Check, Users, User } from 'lucide-react';
import { Button } from '../components/ui/button';
import { Card, CardContent, CardHeader, CardTitle } from '../components/ui/card';
import { toast } from 'sonner';
import axios from 'axios';
import { API } from '../App';

export default function LoginCredentialsView() {
  const navigate = useNavigate();
  const [credentials, setCredentials] = useState({ students: [], parents: [] });
  const [loading, setLoading] = useState(true);
  const [copiedId, setCopiedId] = useState(null);

  useEffect(() => {
    loadCredentials();
  }, []);

  const loadCredentials = async () => {
    try {
      const response = await axios.get(`${API}/auth/login-credentials`);
      setCredentials(response.data);
    } catch (error) {
      console.error('Error loading credentials:', error);
      toast.error('Gabim në ngarkimin e të dhënave');
    }
    setLoading(false);
  };

  const copyToClipboard = (text, id) => {
    navigator.clipboard.writeText(text);
    setCopiedId(id);
    toast.success('U kopjua!');
    setTimeout(() => setCopiedId(null), 2000);
  };

  const handlePrint = () => {
    window.print();
  };

  const exportToCSV = () => {
    // Create CSV content
    let csv = 'Roli,Emri,Email,Password\n';
    
    credentials.students.forEach(student => {
      csv += `Student,${student.name},"${student.email}",${student.password}\n`;
    });
    
    credentials.parents.forEach(parent => {
      csv += `Prind,${parent.name},"${parent.email}",${parent.password}\n`;
    });

    // Create download link
    const blob = new Blob([csv], { type: 'text/csv' });
    const url = window.URL.createObjectURL(blob);
    const a = document.createElement('a');
    a.href = url;
    a.download = 'login-credentials.csv';
    a.click();
    window.URL.revokeObjectURL(url);
    toast.success('CSV u shkarkua!');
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
      {/* Header - Don't print */}
      <div className="bg-white border-b print:hidden">
        <div className="container mx-auto px-4 py-6">
          <div className="flex items-center justify-between">
            <div className="flex items-center gap-4">
              <Button variant="ghost" onClick={() => navigate(-1)}>
                <ArrowLeft className="w-5 h-5" />
              </Button>
              <div>
                <h1 className="text-3xl font-bold" style={{fontFamily: 'Fredoka'}}>
                  Të Dhënat e Hyrjes
                </h1>
                <p className="text-gray-600 mt-1">
                  Kredencialet për {credentials.total_students} studentë dhe {credentials.total_parents} prindër
                </p>
              </div>
            </div>
            
            <div className="flex gap-2">
              <Button variant="outline" onClick={exportToCSV}>
                <Download className="w-4 h-4 mr-2" />
                Shkarko CSV
              </Button>
              <Button onClick={handlePrint}>
                <Printer className="w-4 h-4 mr-2" />
                Printo
              </Button>
            </div>
          </div>
        </div>
      </div>

      <div className="container mx-auto px-4 py-8">
        {/* Teacher Credentials Section */}
        <Card className="mb-8 border-2 border-green-500">
          <CardHeader className="bg-gradient-to-r from-green-500 to-green-600 text-white">
            <CardTitle className="flex items-center gap-2">
              <User className="w-6 h-6" />
              Kredencialet për Mësuesin
            </CardTitle>
          </CardHeader>
          <CardContent className="p-6">
            <div className="bg-blue-50 p-6 rounded-lg border-2 border-blue-200">
              <p className="text-lg font-semibold text-blue-900 mb-4">
                📝 Kredenciale Demo për Mësuesin:
              </p>
              <div className="space-y-3">
                <div className="flex items-center gap-3">
                  <span className="font-bold text-gray-700 w-24">Email:</span>
                  <span className="font-mono text-blue-600">teuta.molla@albot.edu</span>
                  <Button
                    variant="ghost"
                    size="sm"
                    onClick={() => copyToClipboard('teuta.molla@albot.edu', 'teacher-email')}
                    className="print:hidden"
                  >
                    {copiedId === 'teacher-email' ? (
                      <Check className="w-4 h-4 text-green-600" />
                    ) : (
                      <Copy className="w-4 h-4" />
                    )}
                  </Button>
                </div>
                <div className="flex items-center gap-3">
                  <span className="font-bold text-gray-700 w-24">Password:</span>
                  <span className="font-mono text-gray-800">albot2024</span>
                  <Button
                    variant="ghost"
                    size="sm"
                    onClick={() => copyToClipboard('albot2024', 'teacher-pass')}
                    className="print:hidden"
                  >
                    {copiedId === 'teacher-pass' ? (
                      <Check className="w-4 h-4 text-green-600" />
                    ) : (
                      <Copy className="w-4 h-4" />
                    )}
                  </Button>
                </div>
              </div>
            </div>
          </CardContent>
        </Card>

        {/* Students Section */}
        <Card className="mb-8">
          <CardHeader className="bg-gradient-to-r from-blue-500 to-blue-600 text-white">
            <CardTitle className="flex items-center gap-2">
              <Users className="w-6 h-6" />
              Studentët ({credentials.students.length})
            </CardTitle>
          </CardHeader>
          <CardContent className="p-6">
            <div className="overflow-x-auto">
              <table className="w-full">
                <thead>
                  <tr className="border-b-2 border-gray-200">
                    <th className="text-left py-3 px-4 font-semibold text-gray-700">#</th>
                    <th className="text-left py-3 px-4 font-semibold text-gray-700">Emri i Plotë</th>
                    <th className="text-left py-3 px-4 font-semibold text-gray-700">Email</th>
                    <th className="text-left py-3 px-4 font-semibold text-gray-700">Password</th>
                    <th className="text-left py-3 px-4 font-semibold text-gray-700 print:hidden">Veprime</th>
                  </tr>
                </thead>
                <tbody>
                  {credentials.students.map((student, index) => (
                    <tr key={student.id} className="border-b hover:bg-gray-50">
                      <td className="py-3 px-4 text-gray-600">{index + 1}</td>
                      <td className="py-3 px-4 font-medium">{student.name}</td>
                      <td className="py-3 px-4 text-blue-600 font-mono text-sm">{student.email}</td>
                      <td className="py-3 px-4 font-mono text-sm">{student.password}</td>
                      <td className="py-3 px-4 print:hidden">
                        <Button
                          variant="ghost"
                          size="sm"
                          onClick={() => copyToClipboard(`${student.email}\n${student.password}`, student.id)}
                        >
                          {copiedId === student.id ? (
                            <Check className="w-4 h-4 text-green-600" />
                          ) : (
                            <Copy className="w-4 h-4" />
                          )}
                        </Button>
                      </td>
                    </tr>
                  ))}
                </tbody>
              </table>
            </div>
          </CardContent>
        </Card>

        {/* Parents Section */}
        <Card>
          <CardHeader className="bg-gradient-to-r from-purple-500 to-purple-600 text-white">
            <CardTitle className="flex items-center gap-2">
              <User className="w-6 h-6" />
              Prindërit ({credentials.parents.length})
            </CardTitle>
          </CardHeader>
          <CardContent className="p-6">
            <div className="overflow-x-auto">
              <table className="w-full">
                <thead>
                  <tr className="border-b-2 border-gray-200">
                    <th className="text-left py-3 px-4 font-semibold text-gray-700">#</th>
                    <th className="text-left py-3 px-4 font-semibold text-gray-700">Emri</th>
                    <th className="text-left py-3 px-4 font-semibold text-gray-700">Email</th>
                    <th className="text-left py-3 px-4 font-semibold text-gray-700">Password</th>
                    <th className="text-left py-3 px-4 font-semibold text-gray-700 print:hidden">Veprime</th>
                  </tr>
                </thead>
                <tbody>
                  {credentials.parents.map((parent, index) => (
                    <tr key={parent.id} className="border-b hover:bg-gray-50">
                      <td className="py-3 px-4 text-gray-600">{index + 1}</td>
                      <td className="py-3 px-4 font-medium">{parent.name}</td>
                      <td className="py-3 px-4 text-purple-600 font-mono text-sm">{parent.email}</td>
                      <td className="py-3 px-4 font-mono text-sm">{parent.password}</td>
                      <td className="py-3 px-4 print:hidden">
                        <Button
                          variant="ghost"
                          size="sm"
                          onClick={() => copyToClipboard(`${parent.email}\n${parent.password}`, parent.id)}
                        >
                          {copiedId === parent.id ? (
                            <Check className="w-4 h-4 text-green-600" />
                          ) : (
                            <Copy className="w-4 h-4" />
                          )}
                        </Button>
                      </td>
                    </tr>
                  ))}
                </tbody>
              </table>
            </div>
          </CardContent>
        </Card>

        {/* Print Footer */}
        <div className="hidden print:block mt-8 text-center text-gray-500 text-sm">
          <p>ALBOT EDU - Të Dhënat e Hyrjes</p>
          <p>Printuar më: {new Date().toLocaleDateString('sq-AL')}</p>
          <p className="mt-2 text-xs">⚠️ Këto të dhëna janë konfidenciale. Ruaji me kujdes!</p>
        </div>
      </div>

      {/* Print Styles */}
      <style jsx>{`
        @media print {
          @page {
            margin: 1cm;
          }
          body {
            print-color-adjust: exact;
            -webkit-print-color-adjust: exact;
          }
          .print\\:hidden {
            display: none !important;
          }
          .print\\:block {
            display: block !important;
          }
        }
      `}</style>
    </div>
  );
}
