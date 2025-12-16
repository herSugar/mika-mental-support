import React, { useState, useRef, useEffect } from 'react';
import { Send, Loader2, VolumeX, Keyboard, Mic, X } from 'lucide-react';
import { useChat } from '../../hooks/useChat';
import { VoiceRecorder } from './VoiceRecorder';
import { MessageBubble } from './MessageBubble';
import { CrisisModal } from './CrisisModal';

export const ChatInterface: React.FC = () => {
  const [textInput, setTextInput] = useState('');
  const [showCrisisModal, setShowCrisisModal] = useState(false);
  const [useVoice, setUseVoice] = useState(true); // Default to voice mode
  const [showTranscriptModal, setShowTranscriptModal] = useState(false);
  const [transcriptText, setTranscriptText] = useState('');
  const messagesEndRef = useRef<HTMLDivElement>(null);

  const { messages, isLoading, sendMessage, stopAudio, isAudioPlaying } = useChat();

  useEffect(() => {
    scrollToBottom();
  }, [messages]);

  const scrollToBottom = () => {
    messagesEndRef.current?.scrollIntoView({ behavior: 'smooth' });
  };

  const handleSendMessage = async (message: string) => {
    if (!message.trim() || isLoading) return;

    try {
      const response = await sendMessage(message);
      if (response.is_crisis) {
        setShowCrisisModal(true);
      }
    } catch (error) {
      console.error('Error sending message:', error);
    }
  };

  const handleTextSubmit = (e: React.FormEvent) => {
    e.preventDefault();
    handleSendMessage(textInput);
    setTextInput('');
  };

  const handleVoiceRecording = async (audioBlob: Blob, transcript: string) => {
    console.log('Voice recording complete, size:', audioBlob.size, 'bytes');
    console.log('Transcript:', transcript);
    
    // If we have a transcript, send it directly
    if (transcript && transcript.trim()) {
      await handleSendMessage(transcript);
    } else {
      // No transcript - show modal to type manually
      setShowTranscriptModal(true);
      setTranscriptText('');
    }
  };

  const handleSendTranscript = () => {
    if (transcriptText.trim()) {
      handleSendMessage(transcriptText);
      setShowTranscriptModal(false);
      setTranscriptText('');
    }
  };

  return (
    <div className="flex flex-col h-full">
      {/* Messages area */}
      <div className="flex-1 overflow-y-auto p-4 space-y-6">
        {messages.length === 0 && (
          <div className="text-center text-gray-500 mt-8">
            <p className="text-lg">Halo! Aku MIKA 👋</p>
            <p className="mt-2">Aku di sini untuk mendengarkan kamu. Ceritakan apa yang kamu rasakan hari ini.</p>
            <p className="mt-4 text-sm text-indigo-600">
              {useVoice ? '🎤 Mode Suara - Klik tombol mic untuk merekam' : '⌨️ Mode Teks - Ketik pesanmu'}
            </p>
          </div>
        )}

        {messages.map((message, index) => (
          <MessageBubble key={index} message={message} />
        ))}

        {isLoading && (
          <div className="flex items-center space-x-3">
            <div className="w-10 h-10 rounded-full bg-purple-600 flex items-center justify-center">
              <Loader2 className="w-6 h-6 text-white animate-spin" />
            </div>
            <div className="px-4 py-3 bg-gray-100 rounded-2xl">
              <p className="text-gray-600">MIKA sedang mengetik...</p>
            </div>
          </div>
        )}

        <div ref={messagesEndRef} />
      </div>

      {/* Input area */}
      <div className="border-t border-gray-200 p-4 bg-white">
        <div className="max-w-4xl mx-auto">
          {useVoice ? (
            <VoiceRecorder onRecordingComplete={handleVoiceRecording} />
          ) : (
            <form onSubmit={handleTextSubmit} className="flex space-x-2">
              <input
                type="text"
                value={textInput}
                onChange={(e) => setTextInput(e.target.value)}
                placeholder="Ketik pesanmu di sini..."
                className="flex-1 px-4 py-3 border border-gray-300 rounded-lg focus:ring-2 focus:ring-indigo-500 focus:border-transparent"
                disabled={isLoading}
              />
              <button
                type="submit"
                disabled={isLoading || !textInput.trim()}
                className="px-6 py-3 bg-indigo-600 text-white rounded-lg hover:bg-indigo-700 transition disabled:bg-indigo-400 disabled:cursor-not-allowed"
              >
                <Send className="w-5 h-5" />
              </button>
            </form>
          )}

          <div className="mt-3 flex justify-center items-center space-x-4">
            <button
              onClick={() => setUseVoice(!useVoice)}
              className="text-sm text-gray-600 hover:text-gray-900 flex items-center space-x-2 px-4 py-2 rounded-lg hover:bg-gray-100 transition"
            >
              {useVoice ? (
                <>
                  <Keyboard className="w-4 h-4" />
                  <span>Ketik Teks</span>
                </>
              ) : (
                <>
                  <Mic className="w-4 h-4" />
                  <span>Gunakan Suara</span>
                </>
              )}
            </button>

            {isAudioPlaying && (
              <button
                onClick={stopAudio}
                className="text-sm text-red-600 hover:text-red-700 flex items-center space-x-1 px-4 py-2 rounded-lg hover:bg-red-50 transition"
              >
                <VolumeX className="w-4 h-4" />
                <span>Stop Audio</span>
              </button>
            )}
          </div>
        </div>
      </div>

      {/* Transcript Modal - Clean, no audio playback */}
      {showTranscriptModal && (
        <div className="fixed inset-0 bg-black bg-opacity-50 flex items-center justify-center z-50 p-4">
          <div className="bg-white rounded-2xl max-w-md w-full p-6 shadow-2xl">
            <div className="flex justify-between items-start mb-4">
              <h3 className="text-xl font-bold text-gray-900">
                🎤 Rekaman Selesai
              </h3>
              <button
                onClick={() => {
                  setShowTranscriptModal(false);
                  setTranscriptText('');
                }}
                className="text-gray-400 hover:text-gray-600"
              >
                <X className="w-6 h-6" />
              </button>
            </div>

            <p className="text-sm text-gray-600 mb-4">
              Ketik apa yang kamu katakan:
            </p>

            <textarea
              value={transcriptText}
              onChange={(e) => setTranscriptText(e.target.value)}
              className="w-full px-4 py-3 border border-gray-300 rounded-lg focus:ring-2 focus:ring-indigo-500 focus:border-transparent resize-none"
              rows={4}
              placeholder="Contoh: Aku merasa sedih hari ini..."
              autoFocus
            />

            <div className="mt-4 flex space-x-3">
              <button
                onClick={() => {
                  setShowTranscriptModal(false);
                  setTranscriptText('');
                }}
                className="flex-1 px-4 py-3 border border-gray-300 text-gray-700 rounded-lg hover:bg-gray-50 font-medium"
              >
                Batal
              </button>
              <button
                onClick={handleSendTranscript}
                disabled={!transcriptText.trim()}
                className="flex-1 px-4 py-3 bg-indigo-600 text-white rounded-lg hover:bg-indigo-700 disabled:bg-gray-300 disabled:cursor-not-allowed font-medium"
              >
                Kirim
              </button>
            </div>

            <div className="mt-4 p-3 bg-blue-50 rounded-lg">
              <p className="text-xs text-blue-800">
                💡 <strong>Demo Mode:</strong> Suara berhasil direkam. Ketik manual untuk saat ini - fitur STT otomatis dalam pengembangan.
              </p>
            </div>
          </div>
        </div>
      )}

      <CrisisModal isOpen={showCrisisModal} onClose={() => setShowCrisisModal(false)} />
    </div>
  );
};