import { Star, TrendingUp } from 'lucide-react';

export default function LevelProgress({ currentXP = 0, level = 1 }) {
  // Calculate XP needed for next level (exponential growth)
  const xpForNextLevel = level * 100;
  const xpProgress = (currentXP % xpForNextLevel);
  const progressPercentage = (xpProgress / xpForNextLevel) * 100;

  // Determine level tier for visual effects
  const getLevelTier = (lvl) => {
    if (lvl >= 20) return { name: 'Legjendë', color: 'from-purple-500 to-pink-600', emoji: '👑' };
    if (lvl >= 15) return { name: 'Mjeshtër', color: 'from-orange-500 to-red-600', emoji: '🏆' };
    if (lvl >= 10) return { name: 'Ekspert', color: 'from-blue-500 to-cyan-600', emoji: '⭐' };
    if (lvl >= 5) return { name: 'I Avancuar', color: 'from-green-500 to-teal-600', emoji: '🌟' };
    return { name: 'Fillestar', color: 'from-gray-400 to-gray-600', emoji: '🌱' };
  };

  const tier = getLevelTier(level);

  return (
    <div className="bg-white rounded-2xl p-6 shadow-xl border-2 border-gray-200">
      {/* Header */}
      <div className="flex items-center justify-between mb-4">
        <div className="flex items-center gap-3">
          <div className="text-5xl">{tier.emoji}</div>
          <div>
            <div className="text-sm text-gray-600">Niveli Aktual</div>
            <div className="text-3xl font-bold text-gray-900">Nivel {level}</div>
            <div className={`text-xs font-semibold bg-gradient-to-r ${tier.color} text-transparent bg-clip-text`}>
              {tier.name}
            </div>
          </div>
        </div>
        
        <div className="text-right">
          <div className="flex items-center gap-1 text-yellow-600">
            <Star className="w-5 h-5 fill-current" />
            <span className="text-2xl font-bold">{currentXP}</span>
          </div>
          <div className="text-xs text-gray-500">XP Total</div>
        </div>
      </div>

      {/* Progress Bar */}
      <div className="space-y-2">
        <div className="flex justify-between text-sm">
          <span className="text-gray-600">Progresi për Nivel {level + 1}</span>
          <span className="font-semibold text-gray-900">{xpProgress}/{xpForNextLevel} XP</span>
        </div>
        
        <div className="relative h-6 bg-gray-200 rounded-full overflow-hidden shadow-inner">
          {/* Progress fill with gradient */}
          <div 
            className={`h-full bg-gradient-to-r ${tier.color} transition-all duration-500 ease-out flex items-center justify-end pr-2`}
            style={{ width: `${Math.min(progressPercentage, 100)}%` }}
          >
            {progressPercentage > 10 && (
              <div className="text-white text-xs font-bold drop-shadow">
                {Math.round(progressPercentage)}%
              </div>
            )}
          </div>
          
          {/* Animated sparkle on progress */}
          {progressPercentage > 5 && (
            <div 
              className="absolute top-0 h-full flex items-center transition-all duration-500"
              style={{ left: `${Math.min(progressPercentage, 100)}%` }}
            >
              <div className="text-yellow-300 animate-sparkle -ml-2">✨</div>
            </div>
          )}
        </div>

        {/* XP gain message */}
        <div className="flex items-center gap-2 text-xs text-gray-600">
          <TrendingUp className="w-4 h-4 text-green-600" />
          <span>Merr XP duke bërë kuize dhe mësime!</span>
        </div>
      </div>

      {/* Next level preview */}
      <div className="mt-4 pt-4 border-t border-gray-200">
        <div className="flex items-center justify-between text-sm">
          <span className="text-gray-600">Nivel tjetër:</span>
          <div className="flex items-center gap-2">
            <span className="font-semibold text-gray-900">Nivel {level + 1}</span>
            <span className="text-xs text-gray-500">({xpForNextLevel - xpProgress} XP për të shkuar)</span>
          </div>
        </div>
      </div>
    </div>
  );
}
