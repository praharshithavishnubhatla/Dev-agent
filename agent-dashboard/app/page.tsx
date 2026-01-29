"use client";

import { useState } from "react";
import Sidebar from "@/components/Sidebar";
import ChatPanel from "@/components/ChatPanel";

export type Msg = {
  role: "user" | "agent";
  text: string;
};

export type ChatSession = {
  id: string;
  sessionId: string | null;
  messages: Msg[];
};

export default function Home() {
  const [sessions, setSessions] = useState<ChatSession[]>([]);
  const [activeId, setActiveId] = useState<string | null>(null);

  const createNewChat = () => {
    const id = crypto.randomUUID();
    const newSession: ChatSession = {
      id,
      sessionId: null,
      messages: [],
    };

    setSessions((prev) => [newSession, ...prev]);
    setActiveId(id);
  };

  const updateSession = (id: string, updater: (s: ChatSession) => ChatSession) => {
    setSessions((prev) =>
      prev.map((s) => (s.id === id ? updater(s) : s))
    );
  };

  const activeSession =
    sessions.find((s) => s.id === activeId) || null;

  return (
    <main className="flex h-screen overflow-hidden bg-gradient-to-br from-[#050b17] to-[#0a1222]">
      <Sidebar
        sessions={sessions}
        activeId={activeId}
        onNewChat={createNewChat}
        onSelectChat={setActiveId}
      />

      <ChatPanel
        session={activeSession}
        onUpdateSession={updateSession}
        onCreateNew={createNewChat}
      />
    </main>
  );
}
