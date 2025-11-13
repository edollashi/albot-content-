import { Award, Star, Trophy, Target, Zap, Crown, Sparkles } from 'lucide-react';

const achievementTypes = {
  'perfect_score': {
    icon: Trophy,
    color: 'from-yellow-400 to-amber-500',
    textColor: 'text-yellow-900',
    bgColor: 'bg-yellow-50',
    borderColor: 'border-yellow-300',
    title: 'Rezultat i Përsosur',
    description: '100% në një kuiz!'
  },
  'fast_learner': {
    icon: Zap,
    color: 'from-blue-400 to-cyan-500',
    textColor: 'text-blue-900',
    bgColor: 'bg-blue-50',
    borderColor: 'border-blue-300',
    title: 'Nxënës i Shpejtë',
    description: 'Mbarove 5 kuize!'
  },
  'star_student': {
    icon: Star,
    color: 'from-purple-400 to-pink-500',
    textColor: 'text-purple-900',
    bgColor: 'bg-purple-50',
    borderColor: 'border-purple-300',
    title: 'Nxënës Yll',
    description: 'Mesatarja mbi 4.0!'
  },
  'perfect_attendance': {
    icon: Target,
    color: 'from-green-400 to-emerald-500',
    textColor: 'text-green-900',
    bgColor: 'bg-green-50',
    borderColor: 'border-green-300',
    title: 'Prania e Përsosur',
    description: 'Asnjë mungesë!'
  },
  'quiz_master': {
    icon: Crown,
    color: 'from-orange-400 to-red-500',
    textColor: 'text-orange-900',
    bgColor: 'bg-orange-50',
    borderColor: 'border-orange-300',
    title: 'Mjeshtër i Kuizeve',
    description: 'Mbarove 10 kuize!'
  },
  'rising_star': {
    icon: Sparkles,
    color: 'from-pink-400 to-rose-500',
    textColor: 'text-pink-900',
    bgColor: 'bg-pink-50',
    borderColor: 'border-pink-300',
    title: 'Yll në Rritje',
    description: 'Përmirësim konstant!'
  }
};

export default function AchievementBadge({ type, earned = false, size = 'md' }) {
  const achievement = achievementTypes[type];
  if (!achievement) return null;

  const Icon = achievement.icon;
  
  const sizeClasses = {
    sm: 'w-16 h-16',
    md: 'w-24 h-24',
    lg: 'w-32 h-32'
  };

  const iconSizes = {
    sm: 'w-8 h-8',
    md: 'w-12 h-12',
    lg: 'w-16 h-16'
  };

  return (
    <div className={`relative group cursor-pointer transition-all duration-300 ${earned ? 'hover:scale-110' : 'opacity-50 grayscale'}`}>
      {/* Badge Circle */}
      <div className={`${sizeClasses[size]} rounded-full ${earned ? `bg-gradient-to-br ${achievement.color}` : 'bg-gray-300'} 
        shadow-lg flex items-center justify-center border-4 ${earned ? achievement.borderColor : 'border-gray-400'}
        ${earned ? 'animate-pulse-glow' : ''}`}>
        <Icon className={`${iconSizes[size]} ${earned ? 'text-white' : 'text-gray-500'}`} />
      </div>

      {/* Lock icon for locked badges */}
      {!earned && (
        <div className="absolute inset-0 flex items-center justify-center">
          <div className="text-3xl">🔒</div>
        </div>
      )}

      {/* Sparkle effect for earned badges */}
      {earned && (
        <div className="absolute -top-1 -right-1">
          <div className="text-2xl animate-sparkle">✨</div>
        </div>
      )}

      {/* Tooltip */}
      <div className={`absolute bottom-full left-1/2 transform -translate-x-1/2 mb-2 px-4 py-2 ${achievement.bgColor} 
        rounded-lg shadow-xl opacity-0 group-hover:opacity-100 transition-opacity pointer-events-none z-10 whitespace-nowrap`}>
        <div className={`font-bold ${achievement.textColor} text-sm`}>{achievement.title}</div>
        <div className="text-xs text-gray-600">{achievement.description}</div>
        {!earned && <div className="text-xs text-gray-500 mt-1">🔒 Të bllokuar</div>}
      </div>
    </div>
  );
}
