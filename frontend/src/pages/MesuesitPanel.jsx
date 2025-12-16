import { useState } from "react";
import { useNavigate } from "react-router-dom";
import { Card, CardContent, CardHeader, CardTitle } from "../components/ui/card";
import { Button } from "../components/ui/button";
import { 
  Users, Calendar, BookOpen, MessageCircle, CheckCircle, XCircle, 
  Clock, AlertCircle, Plus, Send, LogOut, Home
} from "lucide-react";
import { toast } from "sonner";

// ==================== TË DHËNAT E NXËNËSVE ====================
const NXENESIT = [
  { id: 1, emri: "Aldi Hoxha", email: "aldi@student.al", prindi: "Agron Hoxha" },
  { id: 2, emri: "Besa Kelmendi", email: "besa@student.al", prindi: "Blerta Kelmendi" },
  { id: 3, emri: "Drini Berisha", email: "drini@student.al", prindi: "Dardan Berisha" },
  { id: 4, emri: "Era Gashi", email: "era@student.al", prindi: "Enver Gashi" },
  { id: 5, emri: "Fiona Morina", email: "fiona@student.al", prindi: "Fatmir Morina" },
  { id: 6, emri: "Genti Rexhepi", email: "genti@student.al", prindi: "Gëzim Rexhepi" },
  { id: 7, emri: "Hana Shala", email: "hana@student.al", prindi: "Hasan Shala" },
  { id: 8, emri: "Ilir Krasniqi", email: "ilir@student.al", prindi: "Ibrahim Krasniqi" },
  { id: 9, emri: "Jeta Mustafa", email: "jeta@student.al", prindi: "Jakup Mustafa" },
  { id: 10, emri: "Klea Ahmeti", email: "klea@student.al", prindi: "Kujtim Ahmeti" },
  { id: 11, emri: "Luan Dervishi", email: "luan@student.al", prindi: "Lulzim Dervishi" },
  { id: 12, emri: "Mira Bajrami", email: "mira@student.al", prindi: "Mehmet Bajrami" },
  { id: 13, emri: "Nora Fazliu", email: "nora@student.al", prindi: "Naim Fazliu" },
  { id: 14, emri: "Olti Halili", email: "olti@student.al", prindi: "Osman Halili" },
  { id: 15, emri: "Petra Gjoni", email: "petra@student.al", prindi: "Petrit Gjoni" },
  { id: 16, emri: "Qendrim Hoti", email: "qendrim@student.al", prindi: "Qazim Hoti" },
  { id: 17, emri: "Rina Selmani", email: "rina@student.al", prindi: "Ramiz Selmani" },
  { id: 18, emri: "Sara Limani", email: "sara@student.al", prindi: "Safet Limani" },
  { id: 19, emri: "Toni Bytyqi", email: "toni@student.al", prindi: "Taulant Bytyqi" },
  { id: 20, emri: "Una Gervalla", email: "una@student.al", prindi: "Ukë Gervalla" },
  { id: 21, emri: "Vesa Kryeziu", email: "vesa@student.al", prindi: "Valon Kryeziu" },
  { id: 22, emri: "Xheni Thaqi", email: "xheni@student.al", prindi: "Xhelal Thaqi" },
  { id: 23, emri: "Yll Kuqi", email: "yll@student.al", prindi: "Ymer Kuqi" },
  { id: 24, emri: "Zana Duraku", email: "zana@student.al", prindi: "Zenel Duraku" },
  { id: 25, emri: "Arta Rugova", email: "arta@student.al", prindi: "Arben Rugova" },
  { id: 26, emri: "Blerim Veseli", email: "blerim@student.al", prindi: "Bujar Veseli" },
];

const MESAZHET_FILLESTARE = [
  { id: 1, nga: "Agron Hoxha", femija: "Aldi", teksti: "Përshëndetje! Aldi nuk do të vijë nesër sepse ka vizitë mjekësore.", data: "16 Dhjetor 2024", lexuar: false },
  { id: 2, nga: "Blerta Kelmendi", femija: "Besa", teksti: "A mund të më tregoni si po shkon Besa në matematikë?", data: "15 Dhjetor 2024", lexuar: false },
  { id: 3, nga: "Dardan Berisha", femija: "Drini", teksti: "Faleminderit për punën e mirë me Drinin!", data: "14 Dhjetor 2024", lexuar: true },
  { id: 4, nga: "Enver Gashi", femija: "Era", teksti: "Era ka harruar librin në shtëpi, do ta sjellë nesër.", data: "13 Dhjetor 2024", lexuar: true },
];

const LENDET = [
  { id: "matematike", emri: "Matematikë" },
  { id: "shqip", emri: "Gjuhë Shqipe" },
  { id: "anglisht", emri: "Anglisht" },
  { id: "shkence", emri: "Shkencë" },
  { id: "histori", emri: "Histori" },
  { id: "art", emri: "Art" },
];

// ==================== KOMPONENTI KRYESOR ====================
export default function MesuesitPanel() {
  const navigate = useNavigate();
  const [tabAktiv, setTabAktiv] = useState('lista');
  const [mesazhet, setMesazhet] = useState(MESAZHET_FILLESTARE);
  
  // Mungesat
  const [dataZgjedhur, setDataZgjedhur] = useState(new Date().toISOString().split('T')[0]);
  const [mungesat, setMungesat] = useState({});
  
  // Notat
  const [lendaZgjedhur, setLendaZgjedhur] = useState('matematike');
  const [notat, setNotat] = useState({});
  const [modalNota, setModalNota] = useState(false);
  const [nxenesiZgjedhur, setNxenesiZgjedhur] = useState(null);
  const [notaRe, setNotaRe] = useState({ vlera: 5, lloji: 'kuiz', pershkrimi: '' });
  
  // Mesazhet
  const [pergjigjaText, setPergjigjaText] = useState('');
  const [poPergjigjem, setPoPergjigjem] = useState(null);

  const mesuesja = {
    emri: "Teuta Molla",
    klasa: "Klasa 2A",
    shkolla: "Shkolla Fillore 'Skënderbeu'"
  };

  // Funksionet
  const shenoMungesë = (nxenesiId, statusi) => {
    setMungesat(prev => ({ ...prev, [nxenesiId]: statusi }));
    const emri = NXENESIT.find(n => n.id === nxenesiId)?.emri;
    const statusTekst = {
      prezent: '✓ Prezent',
      mungon: '✗ Mungon',
      vone: '⏰ Vonë',
      arsyetuar: '📝 Arsyetuar'
    }[statusi];
    toast.success(`${emri}: ${statusTekst}`);
  };

  const shtoNote = () => {
    if (!nxenesiZgjedhur) return;
    
    const notaEntry = {
      id: Date.now(),
      vlera: notaRe.vlera,
      lloji: notaRe.lloji,
      pershkrimi: notaRe.pershkrimi,
      data: new Date().toLocaleDateString('sq-AL'),
      lenda: lendaZgjedhur
    };
    
    setNotat(prev => ({
      ...prev,
      [nxenesiZgjedhur.id]: [...(prev[nxenesiZgjedhur.id] || []), notaEntry]
    }));
    
    toast.success(`✓ Nota ${notaRe.vlera} u shtua për ${nxenesiZgjedhur.emri}`);
    setModalNota(false);
    setNxenesiZgjedhur(null);
    setNotaRe({ vlera: 5, lloji: 'kuiz', pershkrimi: '' });
  };

  const mesatarja = (nxenesiId) => {
    const notaList = notat[nxenesiId] || [];
    if (notaList.length === 0) return '-';
    const shuma = notaList.reduce((acc, n) => acc + n.vlera, 0);
    return (shuma / notaList.length).toFixed(1);
  };

  const dergoPergjigje = (mesazhId) => {
    if (!pergjigjaText.trim()) return;
    toast.success('✓ Përgjigja u dërgua!');
    setPergjigjaText('');
    setPoPergjigjem(null);
    setMesazhet(prev => prev.map(m => m.id === mesazhId ? { ...m, lexuar: true } : m));
  };

  const mesazheTeLexuara = mesazhet.filter(m => !m.lexuar).length;

  return (
    <div className="min-h-screen bg-gradient-to-br from-indigo-50 via-blue-50 to-purple-50">
      {/* HEADER */}
      <header className="bg-white shadow-lg sticky top-0 z-20">
        <div className="max-w-7xl mx-auto px-4 py-4">
          <div className="flex items-center justify-between">
            <div className="flex items-center gap-4">
              <div className="w-12 h-12 bg-gradient-to-br from-blue-500 to-purple-600 rounded-full flex items-center justify-center text-white text-xl">
                👩‍🏫
              </div>
              <div>
                <h1 className="text-xl font-bold text-gray-900">Paneli i Mësuesit</h1>
                <p className="text-sm text-gray-600">{mesuesja.emri} • {mesuesja.klasa}</p>
              </div>
            </div>
            <div className="flex items-center gap-3">
              <Button 
                variant="outline" 
                onClick={() => navigate('/')}
                className="flex items-center gap-2"
              >
                <Home className="w-4 h-4" />
                Kryefaqja
              </Button>
              <Button 
                variant="outline"
                onClick={() => {
                  localStorage.clear();
                  navigate('/');
                  toast.success("U shkëputët me sukses");
                }}
                className="flex items-center gap-2 text-red-600 border-red-200 hover:bg-red-50"
              >
                <LogOut className="w-4 h-4" />
                Dil
              </Button>
            </div>
          </div>
        </div>
      </header>

      {/* STATISTIKAT */}
      <div className="max-w-7xl mx-auto px-4 py-6">
        <div className="grid grid-cols-2 md:grid-cols-4 gap-4 mb-6">
          <Card className="bg-gradient-to-br from-blue-500 to-blue-600 text-white border-0">
            <CardContent className="p-5">
              <Users className="w-8 h-8 mb-2 opacity-80" />
              <div className="text-3xl font-bold">{NXENESIT.length}</div>
              <div className="text-sm opacity-90">Nxënës Gjithsej</div>
            </CardContent>
          </Card>
          <Card className="bg-gradient-to-br from-emerald-500 to-emerald-600 text-white border-0">
            <CardContent className="p-5">
              <CheckCircle className="w-8 h-8 mb-2 opacity-80" />
              <div className="text-3xl font-bold">
                {Object.values(mungesat).filter(v => v === 'prezent').length}
              </div>
              <div className="text-sm opacity-90">Prezent Sot</div>
            </CardContent>
          </Card>
          <Card className="bg-gradient-to-br from-red-500 to-red-600 text-white border-0">
            <CardContent className="p-5">
              <XCircle className="w-8 h-8 mb-2 opacity-80" />
              <div className="text-3xl font-bold">
                {Object.values(mungesat).filter(v => v === 'mungon').length}
              </div>
              <div className="text-sm opacity-90">Mungojnë</div>
            </CardContent>
          </Card>
          <Card className="bg-gradient-to-br from-violet-500 to-violet-600 text-white border-0">
            <CardContent className="p-5">
              <MessageCircle className="w-8 h-8 mb-2 opacity-80" />
              <div className="text-3xl font-bold">{mesazheTeLexuara}</div>
              <div className="text-sm opacity-90">Mesazhe të Reja</div>
            </CardContent>
          </Card>
        </div>

        {/* TABS */}
        <Card className="shadow-xl border-0">
          <div className="flex border-b bg-gray-50 rounded-t-lg overflow-hidden">
            {[
              { id: 'lista', ikona: Users, teksti: 'Lista e Nxënësve' },
              { id: 'mungesat', ikona: Calendar, teksti: 'Mungesat' },
              { id: 'notat', ikona: BookOpen, teksti: 'Notat' },
              { id: 'mesazhet', ikona: MessageCircle, teksti: `Mesazhet ${mesazheTeLexuara > 0 ? `(${mesazheTeLexuara})` : ''}` },
            ].map(tab => (
              <button
                key={tab.id}
                onClick={() => setTabAktiv(tab.id)}
                className={`flex-1 py-4 px-3 font-medium flex items-center justify-center gap-2 transition-all ${
                  tabAktiv === tab.id 
                    ? 'bg-white text-blue-600 border-b-2 border-blue-600 shadow-sm' 
                    : 'text-gray-500 hover:text-gray-700 hover:bg-gray-100'
                }`}
              >
                <tab.ikona className="w-5 h-5" />
                <span className="hidden sm:inline">{tab.teksti}</span>
              </button>
            ))}
          </div>

          <CardContent className="p-6">
            {/* TAB: LISTA E NXËNËSVE */}
            {tabAktiv === 'lista' && (
              <div>
                <h2 className="text-xl font-bold mb-4 flex items-center gap-2">
                  📚 Lista e Nxënësve - {mesuesja.klasa}
                </h2>
                <div className="overflow-x-auto rounded-lg border">
                  <table className="w-full">
                    <thead className="bg-gray-50">
                      <tr>
                        <th className="text-left py-3 px-4 font-semibold text-gray-700">#</th>
                        <th className="text-left py-3 px-4 font-semibold text-gray-700">Emri i Nxënësit</th>
                        <th className="text-left py-3 px-4 font-semibold text-gray-700">Email</th>
                        <th className="text-left py-3 px-4 font-semibold text-gray-700">Prindi</th>
                        <th className="text-center py-3 px-4 font-semibold text-gray-700">Mesatarja</th>
                      </tr>
                    </thead>
                    <tbody>
                      {NXENESIT.map((nxenesi) => (
                        <tr key={nxenesi.id} className="border-t hover:bg-blue-50 transition-colors">
                          <td className="py-3 px-4 text-gray-500">{nxenesi.id}</td>
                          <td className="py-3 px-4 font-medium text-gray-900">{nxenesi.emri}</td>
                          <td className="py-3 px-4 text-blue-600">{nxenesi.email}</td>
                          <td className="py-3 px-4 text-gray-600">{nxenesi.prindi}</td>
                          <td className="py-3 px-4 text-center">
                            <span className={`px-3 py-1 rounded-full text-sm font-bold ${
                              mesatarja(nxenesi.id) !== '-'
                                ? parseFloat(mesatarja(nxenesi.id)) >= 4
                                  ? 'bg-green-100 text-green-700'
                                  : parseFloat(mesatarja(nxenesi.id)) >= 3
                                    ? 'bg-yellow-100 text-yellow-700'
                                    : 'bg-red-100 text-red-700'
                                : 'bg-gray-100 text-gray-400'
                            }`}>
                              {mesatarja(nxenesi.id)}
                            </span>
                          </td>
                        </tr>
                      ))}
                    </tbody>
                  </table>
                </div>
              </div>
            )}

            {/* TAB: MUNGESAT */}
            {tabAktiv === 'mungesat' && (
              <div>
                <div className="flex items-center justify-between mb-4">
                  <h2 className="text-xl font-bold flex items-center gap-2">
                    📅 Regjistri i Mungesave
                  </h2>
                  <input
                    type="date"
                    value={dataZgjedhur}
                    onChange={(e) => setDataZgjedhur(e.target.value)}
                    className="border-2 border-gray-200 rounded-lg px-4 py-2 focus:border-blue-500 focus:outline-none"
                  />
                </div>
                <div className="overflow-x-auto rounded-lg border">
                  <table className="w-full">
                    <thead className="bg-gray-50">
                      <tr>
                        <th className="text-left py-3 px-4 font-semibold text-gray-700">#</th>
                        <th className="text-left py-3 px-4 font-semibold text-gray-700">Nxënësi</th>
                        <th className="text-center py-3 px-4 font-semibold text-gray-700">Statusi</th>
                        <th className="text-center py-3 px-4 font-semibold text-gray-700">Veprime</th>
                      </tr>
                    </thead>
                    <tbody>
                      {NXENESIT.map((nxenesi) => (
                        <tr key={nxenesi.id} className="border-t hover:bg-blue-50">
                          <td className="py-3 px-4 text-gray-500">{nxenesi.id}</td>
                          <td className="py-3 px-4 font-medium">{nxenesi.emri}</td>
                          <td className="py-3 px-4 text-center">
                            {mungesat[nxenesi.id] ? (
                              <span className={`px-3 py-1 rounded-full text-sm font-semibold ${
                                mungesat[nxenesi.id] === 'prezent' ? 'bg-green-100 text-green-700' :
                                mungesat[nxenesi.id] === 'mungon' ? 'bg-red-100 text-red-700' :
                                mungesat[nxenesi.id] === 'vone' ? 'bg-yellow-100 text-yellow-700' :
                                'bg-blue-100 text-blue-700'
                              }`}>
                                {mungesat[nxenesi.id] === 'prezent' ? '✓ Prezent' :
                                 mungesat[nxenesi.id] === 'mungon' ? '✗ Mungon' :
                                 mungesat[nxenesi.id] === 'vone' ? '⏰ Vonë' : '📝 Arsyetuar'}
                              </span>
                            ) : (
                              <span className="text-gray-400 text-sm">Pa shënuar</span>
                            )}
                          </td>
                          <td className="py-3 px-4">
                            <div className="flex justify-center gap-2">
                              {[
                                { status: 'prezent', icon: CheckCircle, color: 'green', title: 'Prezent' },
                                { status: 'mungon', icon: XCircle, color: 'red', title: 'Mungon' },
                                { status: 'vone', icon: Clock, color: 'yellow', title: 'Vonë' },
                                { status: 'arsyetuar', icon: AlertCircle, color: 'blue', title: 'Arsyetuar' },
                              ].map(btn => (
                                <button
                                  key={btn.status}
                                  onClick={() => shenoMungesë(nxenesi.id, btn.status)}
                                  className={`p-2 rounded-lg transition-all ${
                                    mungesat[nxenesi.id] === btn.status
                                      ? `bg-${btn.color}-500 text-white shadow-md`
                                      : `bg-${btn.color}-100 text-${btn.color}-600 hover:bg-${btn.color}-200`
                                  }`}
                                  title={btn.title}
                                  style={{
                                    backgroundColor: mungesat[nxenesi.id] === btn.status 
                                      ? btn.color === 'green' ? '#22c55e' : btn.color === 'red' ? '#ef4444' : btn.color === 'yellow' ? '#eab308' : '#3b82f6'
                                      : btn.color === 'green' ? '#dcfce7' : btn.color === 'red' ? '#fee2e2' : btn.color === 'yellow' ? '#fef9c3' : '#dbeafe',
                                    color: mungesat[nxenesi.id] === btn.status 
                                      ? 'white' 
                                      : btn.color === 'green' ? '#16a34a' : btn.color === 'red' ? '#dc2626' : btn.color === 'yellow' ? '#ca8a04' : '#2563eb'
                                  }}
                                >
                                  <btn.icon className="w-5 h-5" />
                                </button>
                              ))}
                            </div>
                          </td>
                        </tr>
                      ))}
                    </tbody>
                  </table>
                </div>
              </div>
            )}

            {/* TAB: NOTAT */}
            {tabAktiv === 'notat' && (
              <div>
                <div className="flex items-center justify-between mb-4">
                  <h2 className="text-xl font-bold flex items-center gap-2">
                    📝 Notat e Nxënësve
                  </h2>
                  <select
                    value={lendaZgjedhur}
                    onChange={(e) => setLendaZgjedhur(e.target.value)}
                    className="border-2 border-gray-200 rounded-lg px-4 py-2 focus:border-blue-500 focus:outline-none"
                  >
                    {LENDET.map(lenda => (
                      <option key={lenda.id} value={lenda.id}>{lenda.emri}</option>
                    ))}
                  </select>
                </div>
                <div className="overflow-x-auto rounded-lg border">
                  <table className="w-full">
                    <thead className="bg-gray-50">
                      <tr>
                        <th className="text-left py-3 px-4 font-semibold text-gray-700">#</th>
                        <th className="text-left py-3 px-4 font-semibold text-gray-700">Nxënësi</th>
                        <th className="text-left py-3 px-4 font-semibold text-gray-700">Notat</th>
                        <th className="text-center py-3 px-4 font-semibold text-gray-700">Mesatarja</th>
                        <th className="text-center py-3 px-4 font-semibold text-gray-700">Veprim</th>
                      </tr>
                    </thead>
                    <tbody>
                      {NXENESIT.map((nxenesi) => (
                        <tr key={nxenesi.id} className="border-t hover:bg-blue-50">
                          <td className="py-3 px-4 text-gray-500">{nxenesi.id}</td>
                          <td className="py-3 px-4 font-medium">{nxenesi.emri}</td>
                          <td className="py-3 px-4">
                            <div className="flex flex-wrap gap-1">
                              {(notat[nxenesi.id] || [])
                                .filter(n => n.lenda === lendaZgjedhur)
                                .map(nota => (
                                  <span 
                                    key={nota.id}
                                    className={`px-2 py-1 rounded text-sm font-bold ${
                                      nota.vlera >= 4 ? 'bg-green-100 text-green-700' :
                                      nota.vlera >= 3 ? 'bg-yellow-100 text-yellow-700' :
                                      'bg-red-100 text-red-700'
                                    }`}
                                    title={`${nota.lloji}: ${nota.pershkrimi || 'Pa përshkrim'}`}
                                  >
                                    {nota.vlera}
                                  </span>
                                ))}
                              {(!notat[nxenesi.id] || notat[nxenesi.id].filter(n => n.lenda === lendaZgjedhur).length === 0) && (
                                <span className="text-gray-400 text-sm">Nuk ka nota</span>
                              )}
                            </div>
                          </td>
                          <td className="py-3 px-4 text-center">
                            <span className={`px-3 py-1 rounded-full text-sm font-bold ${
                              mesatarja(nxenesi.id) !== '-'
                                ? parseFloat(mesatarja(nxenesi.id)) >= 4
                                  ? 'bg-green-100 text-green-700'
                                  : 'bg-yellow-100 text-yellow-700'
                                : 'bg-gray-100 text-gray-400'
                            }`}>
                              {mesatarja(nxenesi.id)}
                            </span>
                          </td>
                          <td className="py-3 px-4 text-center">
                            <Button
                              size="sm"
                              onClick={() => {
                                setNxenesiZgjedhur(nxenesi);
                                setModalNota(true);
                              }}
                              className="bg-blue-500 hover:bg-blue-600"
                            >
                              <Plus className="w-4 h-4 mr-1" />
                              Shto
                            </Button>
                          </td>
                        </tr>
                      ))}
                    </tbody>
                  </table>
                </div>
              </div>
            )}

            {/* TAB: MESAZHET */}
            {tabAktiv === 'mesazhet' && (
              <div>
                <h2 className="text-xl font-bold mb-4 flex items-center gap-2">
                  💬 Mesazhet nga Prindërit
                </h2>
                <div className="space-y-4">
                  {mesazhet.map(msg => (
                    <Card 
                      key={msg.id} 
                      className={`transition-all ${!msg.lexuar ? 'border-l-4 border-l-blue-500 bg-blue-50/50 shadow-md' : 'hover:shadow-md'}`}
                    >
                      <CardContent className="p-5">
                        <div className="flex justify-between items-start mb-3">
                          <div>
                            <span className="font-bold text-gray-900">{msg.nga}</span>
                            <span className="text-gray-500 text-sm ml-2">(Prindi i {msg.femija})</span>
                            {!msg.lexuar && (
                              <span className="ml-2 px-2 py-0.5 bg-blue-500 text-white text-xs rounded-full">I ri</span>
                            )}
                          </div>
                          <span className="text-gray-400 text-sm">{msg.data}</span>
                        </div>
                        <p className="text-gray-700 mb-4 bg-white p-3 rounded-lg">{msg.teksti}</p>
                        
                        {poPergjigjem === msg.id ? (
                          <div className="flex gap-2">
                            <input
                              type="text"
                              value={pergjigjaText}
                              onChange={(e) => setPergjigjaText(e.target.value)}
                              placeholder="Shkruaj përgjigjen tënde..."
                              className="flex-1 border-2 border-gray-200 rounded-lg px-4 py-2 focus:border-blue-500 focus:outline-none"
                            />
                            <Button 
                              onClick={() => dergoPergjigje(msg.id)} 
                              className="bg-green-500 hover:bg-green-600"
                            >
                              <Send className="w-4 h-4 mr-1" />
                              Dërgo
                            </Button>
                            <Button 
                              variant="outline" 
                              onClick={() => setPoPergjigjem(null)}
                            >
                              Anulo
                            </Button>
                          </div>
                        ) : (
                          <Button 
                            variant="outline" 
                            size="sm"
                            onClick={() => setPoPergjigjem(msg.id)}
                            className="border-blue-200 text-blue-600 hover:bg-blue-50"
                          >
                            <MessageCircle className="w-4 h-4 mr-1" />
                            Përgjigju
                          </Button>
                        )}
                      </CardContent>
                    </Card>
                  ))}
                </div>
              </div>
            )}
          </CardContent>
        </Card>
      </div>

      {/* MODAL PËR SHTIMIN E NOTËS */}
      {modalNota && nxenesiZgjedhur && (
        <div className="fixed inset-0 bg-black/50 flex items-center justify-center z-50 p-4">
          <Card className="w-full max-w-md shadow-2xl">
            <CardHeader className="bg-gradient-to-r from-blue-500 to-purple-600 text-white rounded-t-lg">
              <CardTitle>📝 Shto Notë për {nxenesiZgjedhur.emri}</CardTitle>
            </CardHeader>
            <CardContent className="p-6 space-y-4">
              <div>
                <label className="block text-sm font-semibold text-gray-700 mb-2">Nota (1-5)</label>
                <div className="flex gap-2">
                  {[5, 4, 3, 2, 1].map(n => (
                    <button
                      key={n}
                      onClick={() => setNotaRe(prev => ({ ...prev, vlera: n }))}
                      className={`w-12 h-12 rounded-lg font-bold text-lg transition-all ${
                        notaRe.vlera === n 
                          ? 'bg-blue-500 text-white shadow-lg scale-110' 
                          : 'bg-gray-100 text-gray-700 hover:bg-gray-200'
                      }`}
                    >
                      {n}
                    </button>
                  ))}
                </div>
              </div>
              <div>
                <label className="block text-sm font-semibold text-gray-700 mb-2">Lloji i Notës</label>
                <select
                  value={notaRe.lloji}
                  onChange={(e) => setNotaRe(prev => ({ ...prev, lloji: e.target.value }))}
                  className="w-full border-2 border-gray-200 rounded-lg px-4 py-3 focus:border-blue-500 focus:outline-none"
                >
                  <option value="kuiz">Kuiz</option>
                  <option value="test">Test</option>
                  <option value="detyra">Detyrë Shtëpie</option>
                  <option value="gojore">Pyetje Gojore</option>
                  <option value="projekt">Projekt</option>
                </select>
              </div>
              <div>
                <label className="block text-sm font-semibold text-gray-700 mb-2">Përshkrimi (opsional)</label>
                <input
                  type="text"
                  value={notaRe.pershkrimi}
                  onChange={(e) => setNotaRe(prev => ({ ...prev, pershkrimi: e.target.value }))}
                  placeholder="p.sh. Kapitulli 5, Mbledhja"
                  className="w-full border-2 border-gray-200 rounded-lg px-4 py-3 focus:border-blue-500 focus:outline-none"
                />
              </div>
              <div className="flex gap-3 pt-4">
                <Button 
                  onClick={shtoNote} 
                  className="flex-1 bg-green-500 hover:bg-green-600 py-3"
                >
                  ✓ Ruaj Notën
                </Button>
                <Button 
                  variant="outline" 
                  onClick={() => {
                    setModalNota(false);
                    setNxenesiZgjedhur(null);
                  }}
                  className="flex-1 py-3"
                >
                  Anulo
                </Button>
              </div>
            </CardContent>
          </Card>
        </div>
      )}
    </div>
  );
}
