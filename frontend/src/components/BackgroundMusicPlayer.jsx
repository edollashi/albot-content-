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
    <div className="fixed bottom-4 right-4 z-50 flex items-center gap-2 bg-white/90 backdrop-blur-sm p-3 rounded-full shadow-lg border border-gray-200">
      {/* Music Icon */}
      <Music className="w-4 h-4 text-purple-600" />
      
      {/* Toggle Button */}
      <button
        onClick={toggleMusic}
        className="p-2 hover:bg-purple-50 rounded-full transition-colors"
        title={isPlaying ? "Fikni muzikën" : "Ndizni muzikën"}
      >
        {isPlaying ? (
          <Volume2 className="w-5 h-5 text-purple-600" />
        ) : (
          <VolumeX className="w-5 h-5 text-gray-400" />
        )}
      </button>

      {/* Volume Slider (only show when playing) */}
      {isPlaying && (
        <div className="flex items-center gap-2">
          <input
            type="range"
            min="0"
            max="1"
            step="0.1"
            value={volume}
            onChange={handleVolumeChange}
            className="w-20 h-2 bg-purple-200 rounded-lg appearance-none cursor-pointer accent-purple-600"
            title="Volumet"
          />
          <span className="text-xs text-gray-500 w-8">{Math.round(volume * 100)}%</span>
        </div>
      )}
    </div>
  );
}
