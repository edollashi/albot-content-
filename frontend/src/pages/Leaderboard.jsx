import { useState, useEffect } from 'react';
import { useNavigate } from 'react-router-dom';
import { Card, CardContent, CardHeader, CardTitle } from '../components/ui/card';
import { Button } from '../components/ui/button';
import { Trophy, Medal, Crown, Star, TrendingUp, Users, ArrowLeft, Zap, Award } from 'lucide-react';
import { API } from '../App';
import StudentSidebar from '../components/StudentSidebar';
import '../styles/quiz-animations.css';

export default function Leaderboard() {
  const navigate = useNavigate();
  const userId = localStorage.getItem('userId');
  const userGrade = parseInt(localStorage.getItem('userGrade')) || 2;
  
  const [leaderboard, setLeaderboard] = useState([]);
  const [userRank, setUserRank] = useState(null);
  const [viewMode, setViewMode] = useState('global'); // global or grade
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    loadLeaderboard();
    loadUserRank();
  }, [viewMode]);

  const loadLeaderboard = async () => {
    setLoading(true);
    try {
      const endpoint = viewMode === 'global' 
        ? `${API}/leaderboard/global?limit=50`
        : `${API}/leaderboard/grade/${userGrade}?limit=20`;
      
      const res = await fetch(endpoint);
      if (res.ok) {
        const data = await res.json();
        setLeaderboard(data);
      }
    } catch (error) {
      console.error('Error loading leaderboard:', error);
    } finally {
      setLoading(false);
    }
  };

  const loadUserRank = async () => {
    try {
      const res = await fetch(`${API}/leaderboard/user-rank/${userId}`);
      if (res.ok) {
        const data = await res.json();
        setUserRank(data);
      }
    } catch (error) {
      console.error('Error loading user rank:', error);
    }
  };

  const getRankColor = (rank) => {
    if (rank === 1) return 'from-yellow-400 to-amber-500';
    if (rank === 2) return 'from-gray-300 to-gray-400';
    if (rank === 3) return 'from-orange-400 to-orange-600';
    return 'from-blue-400 to-purple-500';
  };

  const getRankIcon = (rank) => {
    if (rank === 1) return <Crown className="w-8 h-8 text-yellow-600" />;
    if (rank === 2) return <Medal className="w-8 h-8 text-gray-600" />;
    if (rank === 3) return <Medal className="w-8 h-8 text-orange-600" />;
    return <Star className="w-6 h-6 text-purple-600" />;
  };

  const getRankEmoji = (rank) => {
    if (rank === 1) return '🥇';
    if (rank === 2) return '🥈';
    if (rank === 3) return '🥉';
    return `#${rank}`;
  };

  if (loading) {
    return (
      <div className="min-h-screen bg-gradient-to-b from-blue-50 to-purple-50 flex items-center justify-center">
        <div className="text-2xl">Duke ngarkuar renditjen...</div>
      </div>
    );
  }

  return (
    <div className="min-h-screen bg-gradient-to-br from-purple-100 via-pink-100 to-blue-100">
      <StudentSidebar />
      
      <div className="flex-1 lg:ml-64 transition-all duration-300">
        {/* Header */}
        <div className="bg-white shadow-md sticky top-0 z-10">
          <div className="max-w-7xl mx-auto px-4 py-4">
            <div className="flex items-center justify-between">
              <div className="flex items-center gap-4">
                <Button variant="outline" onClick={() => navigate(-1)}>
                  <ArrowLeft className="w-5 h-5" />
                </Button>
                <div>
                  <h1 className="text-3xl font-bold text-gray-900 flex items-center gap-2">
                    <Trophy className="w-8 h-8 text-yellow-600" />
                    Renditja
                  </h1>
                  <p className="text-gray-600">Shiko se kush është në krye!</p>
                </div>
              </div>

              {/* View Mode Toggle */}
              <div className="flex gap-2">
                <Button
                  onClick={() => setViewMode('global')}
                  variant={viewMode === 'global' ? 'default' : 'outline'}
                  className={viewMode === 'global' ? 'bg-gradient-to-r from-purple-500 to-pink-500' : ''}
                >
                  <Users className="w-5 h-5 mr-2" />
                  Globale
                </Button>
                <Button
                  onClick={() => setViewMode('grade')}
                  variant={viewMode === 'grade' ? 'default' : 'outline'}
                  className={viewMode === 'grade' ? 'bg-gradient-to-r from-blue-500 to-cyan-500' : ''}
                >
                  <Award className="w-5 h-5 mr-2" />
                  Klasa {userGrade}
                </Button>
              </div>
            </div>
          </div>
        </div>

        <div className="max-w-7xl mx-auto px-4 py-6">
          {/* User's Rank Card (if available) */}
          {userRank && userRank.user_entry && (
            <Card className="mb-6 bg-gradient-to-r from-amber-50 to-orange-50 border-4 border-amber-300 animate-pulse-glow">
              <CardContent className="p-6">
                <div className="flex items-center justify-between">
                  <div className="flex items-center gap-4">
                    <div className="text-5xl">{userRank.user_entry.avatar}</div>
                    <div>
                      <div className="text-sm text-gray-600">Renditja Juaj</div>
                      <div className="text-3xl font-bold text-gray-900">
                        #{userRank.user_rank} nga {userRank.total_users}
                      </div>
                      <div className="text-sm text-gray-600">
                        {userRank.user_entry.xp} XP • Nivel {userRank.user_entry.level}
                      </div>
                    </div>
                  </div>
                  <div className="text-right">
                    <div className="text-4xl font-bold text-purple-600">{userRank.user_entry.xp}</div>
                    <div className="text-sm text-gray-600">Total XP</div>
                  </div>
                </div>
              </CardContent>
            </Card>
          )}

          {/* Top 3 Podium */}
          {leaderboard.length >= 3 && (
            <div className="mb-8 grid grid-cols-3 gap-4 items-end">
              {/* 2nd Place */}
              <Card className="bg-gradient-to-br from-gray-100 to-gray-200 border-4 border-gray-400 transform hover:scale-105 transition-all">
                <CardContent className="p-6 text-center">
                  <div className="text-6xl mb-2">{leaderboard[1].avatar}</div>
                  <div className="text-4xl mb-2">🥈</div>
                  <div className="font-bold text-lg text-gray-900">{leaderboard[1].name}</div>
                  <div className="text-sm text-gray-600 mb-2">Klasa {leaderboard[1].grade}</div>
                  <div className="flex items-center justify-center gap-2 mb-2">
                    <Zap className="w-5 h-5 text-yellow-600" />
                    <span className="text-2xl font-bold text-gray-900">{leaderboard[1].xp}</span>
                  </div>
                  <div className="text-xs text-gray-600">Nivel {leaderboard[1].level}</div>
                </CardContent>
              </Card>

              {/* 1st Place */}
              <Card className="bg-gradient-to-br from-yellow-100 to-amber-200 border-4 border-yellow-400 transform scale-110 hover:scale-115 transition-all animate-pulse-glow">
                <CardContent className="p-8 text-center">
                  <div className="text-8xl mb-3 animate-float">{leaderboard[0].avatar}</div>
                  <div className="text-5xl mb-3">🥇</div>
                  <div className="font-bold text-2xl text-gray-900">{leaderboard[0].name}</div>
                  <div className="text-sm text-gray-700 mb-3">Klasa {leaderboard[0].grade}</div>
                  <div className="flex items-center justify-center gap-2 mb-3">
                    <Crown className="w-7 h-7 text-yellow-700" />
                    <span className="text-4xl font-bold text-yellow-900">{leaderboard[0].xp}</span>
                  </div>
                  <div className="text-sm font-semibold text-yellow-800">
                    KAMPION • Nivel {leaderboard[0].level}
                  </div>
                </CardContent>
              </Card>

              {/* 3rd Place */}
              <Card className="bg-gradient-to-br from-orange-100 to-orange-200 border-4 border-orange-400 transform hover:scale-105 transition-all">
                <CardContent className="p-6 text-center">
                  <div className="text-6xl mb-2">{leaderboard[2].avatar}</div>
                  <div className="text-4xl mb-2">🥉</div>
                  <div className="font-bold text-lg text-gray-900">{leaderboard[2].name}</div>
                  <div className="text-sm text-gray-600 mb-2">Klasa {leaderboard[2].grade}</div>
                  <div className="flex items-center justify-center gap-2 mb-2">
                    <Zap className="w-5 h-5 text-yellow-600" />
                    <span className="text-2xl font-bold text-gray-900">{leaderboard[2].xp}</span>
                  </div>
                  <div className="text-xs text-gray-600">Nivel {leaderboard[2].level}</div>
                </CardContent>
              </Card>
            </div>
          )}

          {/* Rest of Leaderboard */}
          <Card>
            <CardHeader>
              <CardTitle className="flex items-center gap-2">
                <TrendingUp className="w-6 h-6" />
                {viewMode === 'global' ? 'Renditja Globale' : `Renditja - Klasa ${userGrade}`}
              </CardTitle>
            </CardHeader>
            <CardContent>
              <div className="space-y-2">
                {leaderboard.slice(3).map((entry) => {
                  const isCurrentUser = entry.user_id === userId;
                  
                  return (
                    <div
                      key={entry.user_id}
                      className={`flex items-center gap-4 p-4 rounded-xl transition-all ${
                        isCurrentUser
                          ? 'bg-gradient-to-r from-blue-50 to-purple-50 border-2 border-blue-300 scale-105'
                          : 'bg-gray-50 hover:bg-gray-100'
                      }`}
                    >
                      {/* Rank */}
                      <div className="w-16 text-center">
                        <div className={`text-2xl font-bold bg-gradient-to-r ${getRankColor(entry.rank)} text-transparent bg-clip-text`}>
                          {getRankEmoji(entry.rank)}
                        </div>
                      </div>

                      {/* Avatar */}
                      <div className="text-4xl">{entry.avatar}</div>

                      {/* User Info */}
                      <div className="flex-1">
                        <div className="font-bold text-lg text-gray-900 flex items-center gap-2">
                          {entry.name}
                          {isCurrentUser && (
                            <span className="text-xs bg-blue-500 text-white px-2 py-0.5 rounded-full">
                              Ti
                            </span>
                          )}
                        </div>
                        <div className="text-sm text-gray-600">
                          Klasa {entry.grade} • {entry.quizzes_completed} kuize • Mesatarja: {entry.average_grade}
                        </div>
                      </div>

                      {/* Stats */}
                      <div className="text-right">
                        <div className="flex items-center gap-2 justify-end mb-1">
                          <Zap className="w-5 h-5 text-yellow-600" />
                          <span className="text-2xl font-bold text-gray-900">{entry.xp}</span>
                        </div>
                        <div className="text-xs text-gray-600">Nivel {entry.level}</div>
                        {entry.achievements_count > 0 && (
                          <div className="text-xs text-purple-600 font-semibold mt-1">
                            🏆 {entry.achievements_count} Arritje
                          </div>
                        )}
                      </div>
                    </div>
                  );
                })}
              </div>

              {/* Empty state */}
              {leaderboard.length === 0 && (
                <div className="text-center py-12">
                  <div className="text-6xl mb-4">🏆</div>
                  <h3 className="text-2xl font-bold text-gray-700 mb-2">Asnjë student</h3>
                  <p className="text-gray-600">Bëni kuize për të hyrë në renditje!</p>
                </div>
              )}
            </CardContent>
          </Card>
        </div>
      </div>
    </div>
  );
}
