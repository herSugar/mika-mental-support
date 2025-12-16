import React, { useEffect, useRef, useState } from 'react';
import { Mic, MicOff, AlertCircle, Info } from 'lucide-react';
import { useVoiceRecorder } from '../../hooks/useVoiceRecorder';

interface VoiceRecorderProps {
  onRecordingComplete: (audioBlob: Blob, transcript: string) => void;
}

export const VoiceRecorder: React.FC<VoiceRecorderProps> = ({ onRecordingComplete }) => {
  const {
    isRecording,
    audioLevel,
    recordingTime,
    startRecording,
    stopRecording,
    error,
  } = useVoiceRecorder();

  const [liveTranscript, setLiveTranscript] = useState('');
  const [sttStatus, setSttStatus] = useState<string>('idle');
  const [sttError, setSttError] = useState<string>('');
  const recognitionRef = useRef<any>(null);

  // Check STT support on mount
  useEffect(() => {
    const SpeechRecognition = (window as any).SpeechRecognition || 
                              (window as any).webkitSpeechRecognition;
    
    if (!SpeechRecognition) {
      setSttStatus('not-supported');
      setSttError('Browser tidak mendukung Speech Recognition. Gunakan Chrome atau Edge.');
    } else {
      setSttStatus('supported');
    }
  }, []);

  useEffect(() => {
    if (isRecording) {
      startLiveTranscription();
    } else {
      stopLiveTranscription();
    }
  }, [isRecording]);

  const startLiveTranscription = () => {
    const SpeechRecognition = (window as any).SpeechRecognition || 
                              (window as any).webkitSpeechRecognition;
    
    if (!SpeechRecognition) {
      setSttStatus('not-supported');
      return;
    }

    try {
      const recognition = new SpeechRecognition();
      recognition.lang = 'id-ID'; // Indonesian
      recognition.continuous = true;
      recognition.interimResults = true;

      recognition.onstart = () => {
        console.log('🎤 Speech recognition started');
        setSttStatus('listening');
        setSttError('');
      };

      recognition.onresult = (event: any) => {
        console.log('📝 Speech recognition result:', event);
        let transcript = '';
        for (let i = 0; i < event.results.length; i++) {
          transcript += event.results[i][0].transcript;
        }
        console.log('Transcript:', transcript);
        setLiveTranscript(transcript);
        setSttStatus('transcribing');
      };

      recognition.onerror = (event: any) => {
        console.error('❌ Speech recognition error:', event.error);
        setSttStatus('error');
        
        if (event.error === 'not-allowed') {
          setSttError('Izin mikrofon ditolak. Izinkan akses mikrofon di pengaturan browser.');
        } else if (event.error === 'network') {
          setSttError('Koneksi internet diperlukan untuk Speech Recognition.');
        } else if (event.error === 'no-speech') {
          setSttError('Tidak ada suara terdeteksi. Coba bicara lebih keras.');
        } else {
          setSttError(`Error: ${event.error}`);
        }
      };

      recognition.onend = () => {
        console.log('🔴 Speech recognition ended');
        // Restart if still recording
        if (isRecording && recognitionRef.current) {
          try {
            setTimeout(() => {
              recognition.start();
            }, 100);
          } catch (e) {
            console.log('Could not restart recognition:', e);
          }
        }
      };

      recognition.start();
      recognitionRef.current = recognition;
      console.log('✅ Starting speech recognition...');
    } catch (error) {
      console.error('Error starting speech recognition:', error);
      setSttStatus('error');
      setSttError('Gagal memulai Speech Recognition');
    }
  };

  const stopLiveTranscription = () => {
    if (recognitionRef.current) {
      try {
        recognitionRef.current.stop();
        recognitionRef.current = null;
        console.log('⏹️ Speech recognition stopped');
      } catch (e) {
        console.log('Recognition already stopped');
      }
    }
  };

  const handleToggleRecording = async () => {
    if (isRecording) {
      const audioBlob = await stopRecording();
      const finalTranscript = liveTranscript;
      setLiveTranscript('');
      
      if (audioBlob) {
        onRecordingComplete(audioBlob, finalTranscript);
      }
    } else {
      setLiveTranscript('');
      setSttError('');
      await startRecording();
    }
  };

  const formatTime = (seconds: number) => {
    const mins = Math.floor(seconds / 60);
    const secs = seconds % 60;
    return `${mins}:${secs.toString().padStart(2, '0')}`;
  };

  return (
    <div className="flex flex-col items-center space-y-4">
      {/* STT Status Indicator */}
      {sttStatus !== 'idle' && (
        <div className={`px-4 py-2 rounded-lg text-xs flex items-center space-x-2 ${
          sttStatus === 'not-supported' ? 'bg-yellow-50 text-yellow-700' :
          sttStatus === 'error' ? 'bg-red-50 text-red-700' :
          sttStatus === 'listening' ? 'bg-blue-50 text-blue-700' :
          sttStatus === 'transcribing' ? 'bg-green-50 text-green-700' :
          'bg-gray-50 text-gray-700'
        }`}>
          <Info className="w-4 h-4" />
          <span>
            {sttStatus === 'not-supported' && 'STT tidak didukung di browser ini'}
            {sttStatus === 'supported' && 'STT siap'}
            {sttStatus === 'listening' && 'Mendengarkan...'}
            {sttStatus === 'transcribing' && 'Mentranskripsi...'}
            {sttStatus === 'error' && sttError}
          </span>
        </div>
      )}

      {error && (
        <div className="bg-red-50 border border-red-200 rounded-lg p-4 max-w-md">
          <div className="flex items-start space-x-3">
            <AlertCircle className="w-5 h-5 text-red-500 flex-shrink-0 mt-0.5" />
            <div>
              <p className="text-sm text-red-800 font-medium">Microphone Error</p>
              <p className="text-sm text-red-600 mt-1">{error}</p>
            </div>
          </div>
        </div>
      )}

      <button
        onClick={handleToggleRecording}
        disabled={!!error}
        className={`p-6 rounded-full transition-all ${
          isRecording
            ? 'bg-red-500 hover:bg-red-600 animate-pulse'
            : 'bg-indigo-600 hover:bg-indigo-700'
        } ${error ? 'opacity-50 cursor-not-allowed' : ''}`}
      >
        {isRecording ? (
          <MicOff className="w-8 h-8 text-white" />
        ) : (
          <Mic className="w-8 h-8 text-white" />
        )}
      </button>

      {isRecording && (
        <>
          <div className="w-full max-w-xs">
            <div className="h-2 bg-gray-200 rounded-full overflow-hidden">
              <div
                className="h-full bg-indigo-600 transition-all duration-100"
                style={{ width: `${audioLevel * 100}%` }}
              />
            </div>
          </div>

          <div className="text-gray-600 font-mono text-lg">
            {formatTime(recordingTime)}
          </div>

          {/* Live Transcript Display */}
          {liveTranscript ? (
            <div className="max-w-md w-full p-4 bg-indigo-50 border border-indigo-200 rounded-lg">
              <p className="text-xs text-indigo-600 font-medium mb-1">Kamu berkata:</p>
              <p className="text-sm text-gray-800">{liveTranscript}</p>
            </div>
          ) : (
            <div className="max-w-md w-full p-3 bg-gray-50 border border-gray-200 rounded-lg">
              <p className="text-xs text-gray-600 text-center">
                {sttStatus === 'listening' ? '🎤 Menunggu suara...' : 
                 sttStatus === 'not-supported' ? '⌨️ Ketik manual setelah rekaman' :
                 '🎤 Mulai bicara untuk melihat transkripsi'}
              </p>
            </div>
          )}

          <div className="text-sm text-gray-400 text-center">
            Akan berhenti otomatis setelah 8 detik diam
          </div>
        </>
      )}

      {!isRecording && !error && (
        <div className="text-gray-600 text-center">
          <p className="font-medium">Klik untuk mulai merekam</p>
          <p className="text-sm text-gray-500 mt-1">Pastikan izinkan akses mikrofon</p>
        </div>
      )}
    </div>
  );
};