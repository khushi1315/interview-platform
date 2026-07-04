import React, { useState } from 'react';
import { Button } from '@/components/ui/button';
import { FileInput } from '@/components/ui/file-input';

export default function ResumeUploader({ onUpload }) {
  const [isUploading, setIsUploading] = useState(false);
  const [error, setError] = useState('');

  const handleFileChange = async (event) => {
    const file = event.target.files[0];
    if (!file) return;

    // Validate file type and size
    if (file.type !== 'application/pdf') {
      setError('Please upload a PDF file.');
      return;
    }

    if (file.size > 5 * 1024 * 1024) {
      setError('File size must be less than 5MB.');
      return;
    }

    setError('');
    setIsUploading(true);

    try {
      await onUpload(file);
    } catch (err) {
      setError('Failed to upload resume. Please try again.');
    } finally {
      setIsUploading(false);
    }
  };

  return (
    <div className="max-w-3xl mx-auto">
      <div className="bg-gray-800 rounded-2xl p-8 text-center border-2 border-dashed border-gray-600 hover:border-blue-500 transition">
        <input
          type="file"
          accept=".pdf"
          onChange={handleFileChange}
          className="hidden"
          id="resume-upload"
        />

        <label
          htmlFor="resume-upload"
          className="cursor-pointer flex flex-col items-center justify-center py-12"
        >
          <svg className="w-16 h-16 text-gray-400 mb-4" fill="none" stroke="currentColor" viewBox="0 0 24 24" xmlns="http://www.w3.org/2000/svg">
            <path strokeLinecap="round" strokeLinejoin="round" strokeWidth="2" d="M7 16a4 4 0 01-.88-7.903A5 5 0 1115.9 6L16 6a5 5 0 011 9.9M15 13l-3-3m0 0l-3 3m3-3v12"></path>
          </svg>
          <p className="text-gray-400 mb-2">Drag and drop your resume here</p>
          <p className="text-sm text-gray-500 mb-4">or click to browse</p>
          <Button variant="outline" className="px-6">Choose PDF</Button>
          <p className="mt-4 text-xs text-gray-500">PDF only, max 5MB</p>
        </label>

        {isUploading && (
          <div className="mt-4 p-4 bg-gray-700 rounded-lg">
            <div className="animate-spin rounded-full h-6 w-6 border-b-2 border-blue-500 mx-auto mb-2"></div>
            <p className="text-blue-300">Analyzing your resume...</p>
          </div>
        )}

        {error && (
          <div className="mt-4 p-4 bg-red-500 bg-opacity-20 border border-red-500 rounded-lg">
            <p className="text-red-300">{error}</p>
          </div>
        )}
      </div>
    </div>
  );
}