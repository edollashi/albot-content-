import { useState, useEffect, useRef } from 'react';
import { Volume2, VolumeX, Music } from 'lucide-react';

/**
 * Background Music Player Component
 * Plays ambient/focus music during quizzes with toggle and volume controls
 */
export default function BackgroundMusicPlayer({ autoPlay = false }) {
  const [isPlaying, setIsPlaying] = useState(false);
  const [volume, setVolume] = useState(0.3); // Default 30% volume
  const audioRef = useRef(null);

  // Load user preference from localStorage
  useEffect(() => {
    const savedMusicPreference = localStorage.getItem('backgroundMusicEnabled');
    const savedVolume = localStorage.getItem('backgroundMusicVolume');
    
    if (savedMusicPreference === 'true' || autoPlay) {
      setIsPlaying(true);
    }
    
    if (savedVolume) {
      setVolume(parseFloat(savedVolume));
    }
  }, [autoPlay]);

  // Create ambient background music using Web Audio API
  useEffect(() => {
    const audioContext = new (window.AudioContext || window.webkitAudioContext)();
    const oscillators = [];
    const gainNodes = [];

    const createAmbientSound = () => {
      // Create a calming ambient soundscape with multiple oscillators
      const frequencies = [220, 275, 330, 440]; // A minor chord
      
      frequencies.forEach((freq, index) => {
        const oscillator = audioContext.createOscillator();
        const gainNode = audioContext.createGain();
        
        oscillator.type = 'sine';
        oscillator.frequency.setValueAtTime(freq, audioContext.currentTime);
        
        // Very soft volume for ambient effect
        gainNode.gain.setValueAtTime(volume * 0.1, audioContext.currentTime);
        
        oscillator.connect(gainNode);
        gainNode.connect(audioContext.destination);
        
        oscillators.push(oscillator);
        gainNodes.push(gainNode);
      });

      return { oscillators, gainNodes, audioContext };
    };

    let sound = null;

    if (isPlaying) {
      sound = createAmbientSound();
      sound.oscillators.forEach(osc => osc.start());
    }

    // Cleanup
    return () => {
      if (sound) {
        sound.oscillators.forEach(osc => {
          try {
            osc.stop();
          } catch (e) {
            // Ignore if already stopped
          }
        });
        sound.audioContext.close();
      }
    };
  }, [isPlaying, volume]);

  const toggleMusic = () => {
    const newState = !isPlaying;
    setIsPlaying(newState);
    localStorage.setItem('backgroundMusicEnabled', newState.toString());
  };

  const handleVolumeChange = (e) => {
    const newVolume = parseFloat(e.target.value);
    setVolume(newVolume);
    localStorage.setItem('backgroundMusicVolume', newVolume.toString());
  };

  return (
    <div className="fixed bottom-6 right-6 z-[999] flex flex-col items-end gap-2">
      {/* Music Control Panel */}
      <div className="bg-gradient-to-r from-purple-500 to-blue-500 p-4 rounded-2xl shadow-2xl border-2 border-white flex items-center gap-3">
        {/* Music Icon - Always visible */}
        <Music className="w-6 h-6 text-white animate-pulse" />
        
        {/* Status Text */}
        <div className="text-white text-sm font-medium min-w-[80px]">
          {isPlaying ? "🎵 Duke luajtur" : "🔇 E fikur"}
        </div>
        
        {/* Toggle Button - Large and obvious */}
        <button
          onClick={toggleMusic}
          className={`p-3 rounded-full transition-all transform hover:scale-110 ${
            isPlaying 
              ? 'bg-white text-purple-600 shadow-lg' 
              : 'bg-white/30 text-white hover:bg-white/50'
          }`}
          title={isPlaying ? "Fikni muzikën" : "Ndizni muzikën"}
        >
          {isPlaying ? (
            <Volume2 className="w-6 h-6" />
          ) : (
            <VolumeX className="w-6 h-6" />
          )}
        </button>

        {/* Volume Slider - Always visible */}
        <div className="flex items-center gap-2 bg-white/20 px-3 py-2 rounded-full">
          <input
            type="range"
            min="0"
            max="1"
            step="0.1"
            value={volume}
            onChange={handleVolumeChange}
            disabled={!isPlaying}
            className="w-24 h-2 bg-white/30 rounded-lg appearance-none cursor-pointer accent-white"
            style={{
              opacity: isPlaying ? 1 : 0.5
            }}
            title="Volumet"
          />
          <span className="text-white text-sm font-bold w-10">{Math.round(volume * 100)}%</span>
        </div>
      </div>
      
      {/* Help Text */}
      {!isPlaying && (
        <div className="bg-yellow-100 text-yellow-800 px-3 py-2 rounded-lg text-xs shadow-lg border border-yellow-300 animate-bounce">
          👆 Kliko për të dëgjuar muzikë!
        </div>
      )}
    </div>
  );
}
