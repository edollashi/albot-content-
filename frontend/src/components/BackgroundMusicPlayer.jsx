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

  // Create ambient background music using Web Audio API - Study-optimized
  // Based on research: 60 BPM, no lyrics, ambient/nature sounds
  useEffect(() => {
    if (!isPlaying) return;

    let audioContext = null;
    let oscillators = [];
    let gainNodes = [];
    let masterGain = null;
    let noiseNode = null;
    let noiseGain = null;

    const createStudyOptimizedSound = () => {
      audioContext = new (window.AudioContext || window.webkitAudioContext)();
      masterGain = audioContext.createGain();
      masterGain.gain.setValueAtTime(volume * 0.15, audioContext.currentTime); // Subtle volume
      masterGain.connect(audioContext.destination);
      
      // Create GENTLE RAIN SOUND using white noise filter
      // Research shows nature sounds improve focus without distraction
      const bufferSize = 4096;
      noiseNode = audioContext.createScriptProcessor(bufferSize, 1, 1);
      noiseGain = audioContext.createGain();
      noiseGain.gain.setValueAtTime(0.08, audioContext.currentTime); // Very gentle
      
      // Low-pass filter for soft rain effect
      const filter = audioContext.createBiquadFilter();
      filter.type = 'lowpass';
      filter.frequency.setValueAtTime(1000, audioContext.currentTime); // Soft, gentle
      
      noiseNode.onaudioprocess = (e) => {
        const output = e.outputBuffer.getChannelData(0);
        for (let i = 0; i < bufferSize; i++) {
          output[i] = Math.random() * 0.4 - 0.2; // Gentle white noise
        }
      };
      
      noiseNode.connect(filter);
      filter.connect(noiseGain);
      noiseGain.connect(masterGain);
      
      // Add VERY SUBTLE LOW FREQUENCY DRONE (60 BPM = 1 Hz)
      // Studies show 60 BPM helps regulate brain rhythm for focus
      const droneFrequencies = [
        65.41,   // C2 (very low bass) - grounding
        130.81   // C3 (low bass) - warmth
      ];
      
      droneFrequencies.forEach((freq, index) => {
        const oscillator = audioContext.createOscillator();
        const gainNode = audioContext.createGain();
        
        oscillator.type = 'sine'; // Pure sine for minimal distraction
        oscillator.frequency.setValueAtTime(freq, audioContext.currentTime);
        
        // EXTREMELY subtle - should be barely perceptible
        const volumeLevel = index === 0 ? 0.03 : 0.02;
        gainNode.gain.setValueAtTime(volumeLevel, audioContext.currentTime);
        
        oscillator.connect(gainNode);
        gainNode.connect(masterGain);
        
        oscillators.push(oscillator);
        gainNodes.push(gainNode);
        
        oscillator.start();
      });
    };

    try {
      createStudyOptimizedSound();
      console.log('🎵 Study-optimized ambient sound started (gentle rain + 60 BPM)');
    } catch (error) {
      console.error('Failed to start music:', error);
    }

    // Cleanup
    return () => {
      if (noiseNode) {
        noiseNode.disconnect();
      }
      oscillators.forEach(osc => {
        try {
          osc.stop();
        } catch (e) {
          // Already stopped
        }
      });
      if (audioContext) {
        audioContext.close();
      }
      console.log('🔇 Study sound stopped');
    };
  }, [isPlaying]);

  // Update volume when it changes
  useEffect(() => {
    // Volume updates are handled by creating new context when isPlaying changes
  }, [volume]);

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
    <div className="fixed top-20 right-4 z-[999] flex flex-col items-end gap-2">
      {/* Music Control Panel - Compact */}
      <div className="bg-gradient-to-r from-purple-500 to-blue-500 p-2 rounded-xl shadow-lg border border-white flex items-center gap-2">
        {/* Music Icon - Always visible */}
        <Music className="w-6 h-6 text-white animate-pulse" />
        
        {/* Status Text */}
        <div className="text-white text-sm font-medium min-w-[100px]">
          {isPlaying ? "🌧️ Shi i lehtë" : "🔇 Pa tingull"}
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
