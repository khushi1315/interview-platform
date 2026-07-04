import React, { useState, useRef } from 'react';
import { Button } from '@/components/ui/button';
import { Textarea } from '@/components/ui/textarea';

export default function AnswerInput({ answer, onChange, onSubmit }) {
  const [wordCount, setWordCount] = useState(0);
  const [charCount, setCharCount] = useState(0);
  const textareaRef = useRef(null);

  const handleInputChange = (e) => {
    const value = e.target.value;
    onChange(value);
    setWordCount(value.trim().split(/\s+/).filter(word => word.length > 0).length);
    setCharCount(value.length);
  };

  // Auto-resize textarea
  React.useEffect(() => {
    if (textareaRef.current) {
      textareaRef.current.style.height = 'auto';
      textareaRef.current.style.height = textareaRef.current.scrollHeight + 'px';
    }
  }, [answer]);

  return (
    <div className="bg-gray-800 rounded-2xl p-6">
      <label className="block text-sm font-medium text-gray-300 mb-2">Your Answer</label>
      <Textarea
        ref={textareaRef}
        value={answer}
        onChange={handleInputChange}
        placeholder="Type your answer here or press the voice button to speak..."
        className="min-h-[150px] max-h-[300px] resize-none bg-gray-700 border-gray-600 text-white placeholder-gray-400"
      />

      <div className="flex justify-between mt-3 text-sm text-gray-400">
        <span>{charCount} characters</span>
        <span>{wordCount} words</span>
      </div>

      <div className="mt-6 flex justify-end">
        <Button
          onClick={onSubmit}
          className="bg-green-600 hover:bg-green-700"
          disabled={!answer.trim()}
        >
          Submit Answer
        </Button>
      </div>
    </div>
  );
}