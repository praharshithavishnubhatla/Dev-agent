"use client";

import { useState } from "react";
import { Send, Trash2 } from "lucide-react";

interface Props {
  onSend: (msg: string) => void;
  onReset: () => void;
}

export default function MessageInput({ onSend, onReset }: Props) {
  const [value, setValue] = useState("");

  const handleSubmit = () => {
    if (!value.trim()) return;
    onSend(value);
    setValue("");
  };

  return (
    <div className="p-6 border-t border-white/10 bg-black/30 backdrop-blur">
      <div className="flex gap-3">
        <textarea
          value={value}
          onChange={(e) => setValue(e.target.value)}
          placeholder="Type your message..."
          className="flex-1 resize-none rounded-xl bg-white/5 px-4 py-3 outline-none focus:ring-1 focus:ring-accent"
          rows={2}
          onKeyDown={(e) => {
            if (e.key === "Enter" && !e.shiftKey) {
              e.preventDefault();
              handleSubmit();
            }
          }}
        />

        <button
          onClick={handleSubmit}
          className="w-12 h-12 rounded-xl bg-accent text-black flex items-center justify-center hover:scale-105 transition"
        >
          <Send size={18} />
        </button>
      </div>

      <div className="flex justify-between mt-2 text-xs text-gray-500">
        <span>Press Enter to send, Shift + Enter for new line</span>

        <button
          onClick={onReset}
          className="flex items-center gap-1 hover:text-red-400"
        >
          <Trash2 size={12} /> Clear
        </button>
      </div>
    </div>
  );
}
