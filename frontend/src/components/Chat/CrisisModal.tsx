// frontend/src/components/Chat/CrisisModal.tsx
import React from 'react';
import { X, Phone } from 'lucide-react';
import { CRISIS_HOTLINES } from '@/utils/constants';

interface CrisisModalProps {
  isOpen: boolean;
  onClose: () => void;
}

export const CrisisModal: React.FC<CrisisModalProps> = ({ isOpen, onClose }) => {
  if (!isOpen) return null;

  return (
    <div className="fixed inset-0 bg-black bg-opacity-50 flex items-center justify-center z-50 p-4">
      <div className="bg-white rounded-2xl max-w-md w-full p-6">
        <div className="flex justify-between items-start mb-4">
          <h2 className="text-2xl font-bold text-gray-900">Crisis Support</h2>
          <button
            onClick={onClose}
            className="text-gray-400 hover:text-gray-600"
          >
            <X className="w-6 h-6" />
          </button>
        </div>

        <p className="text-gray-600 mb-6">
          If you're in crisis or need immediate support, please contact one of these hotlines:
        </p>

        <div className="space-y-4">
          {CRISIS_HOTLINES.map((hotline, index) => (
            <div
              key={index}
              className="flex items-center space-x-3 p-4 bg-gray-50 rounded-lg"
            >
              <Phone className="w-5 h-5 text-indigo-600 flex-shrink-0" />
              <div>
                <div className="font-semibold text-gray-900">{hotline.name}</div>
                <div className="text-indigo-600 font-mono">{hotline.number}</div>
              </div>
            </div>
          ))}
        </div>

        <p className="mt-6 text-sm text-gray-500">
          These services are available 24/7 and are confidential.
        </p>
      </div>
    </div>
  );
};