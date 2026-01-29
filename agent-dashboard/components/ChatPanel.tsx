"use client";

import { useEffect, useRef, useState } from "react";
import Header from "./Header";
import MessageInput from "./MessageInput";
import { sendMessage } from "@/services/agentApi";
import { ChatSession, Msg } from "@/app/page";

export default function ChatPanel({
  session,
  onUpdateSession,
  onCreateNew,
}: {
  session: ChatSession | null;
  onUpdateSession: (id: string, fn: (s: ChatSession) => ChatSession) => void;
  onCreateNew: () => void;
}) {
  const bottomRef = useRef<HTMLDivElement>(null);

  useEffect(() => {
    bottomRef.current?.scrollIntoView({ behavior: "smooth" });
  }, [session?.messages]);

  if (!session) {
    return (
      <section className="flex-1 flex items-center justify-center">
        <button
          onClick={onCreateNew}
          className="px-6 py-3 bg-teal-400 text-black rounded-xl"
        >
          Start New Chat
        </button>
      </section>
    );
  }

  const handleSend = async (text: string) => {
    if (!text.trim()) return;

    onUpdateSession(session.id, (s) => ({
      ...s,
      messages: [...s.messages, { role: "user", text }],
    }));

    try {
      const res = await sendMessage({
        message: text,
        session_id: session.sessionId,
      });

      onUpdateSession(session.id, (s) => ({
        ...s,
        sessionId: res.session_id,
        messages: [...s.messages, { role: "agent", text: res.response }],
      }));
    } catch {
      onUpdateSession(session.id, (s) => ({
        ...s,
        messages: [
          ...s.messages,
          { role: "agent", text: "⚠️ Error connecting." },
        ],
      }));
    }
  };

  return (
    <section className="flex-1 flex flex-col relative">
      <Header />

      <div className="flex-1 overflow-y-auto px-8 py-6 space-y-6 flex flex-col">
        {session.messages.map((m, i) => (
          <div
            key={i}
            className={`w-fit max-w-[70%] px-4 py-3 rounded-xl ${
              m.role === "user"
                ? "self-end bg-teal-400 text-black"
                : "self-start bg-white/10"
            }`}
          >
            {m.text}
          </div>
        ))}

        <div ref={bottomRef} />
      </div>

      <MessageInput onSend={handleSend} onReset={onCreateNew} />
    </section>
  );
}
