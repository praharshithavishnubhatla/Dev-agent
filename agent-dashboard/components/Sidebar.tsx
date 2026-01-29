import { MessageSquare, Sparkles } from "lucide-react";
import { ChatSession } from "@/app/page";

export default function Sidebar({
  sessions,
  activeId,
  onNewChat,
  onSelectChat,
}: {
  sessions: ChatSession[];
  activeId: string | null;
  onNewChat: () => void;
  onSelectChat: (id: string) => void;
}) {
  return (
    <aside className="w-[260px] bg-white/5 backdrop-blur-xl border-r border-white/10 flex flex-col p-4">
      {/* Header */}
      <div className="flex items-center gap-3 mb-6">
        <div className="w-10 h-10 bg-teal-400 text-black rounded-lg flex items-center justify-center">
          ⚡
        </div>
        <div>
          <h2 className="font-semibold">AI Agent</h2>
          <p className="text-xs text-gray-400">Dashboard</p>
        </div>
      </div>

      {/* New Chat */}
      <button
        onClick={onNewChat}
        className="mb-4 w-full flex items-center gap-2 justify-center py-3 rounded-xl bg-white/10 hover:bg-white/20 transition"
      >
        <Sparkles size={16} />
        New Chat
      </button>

      {/* History */}
      <div className="flex-1 overflow-y-auto space-y-1">
        {sessions.map((s) => (
          <button
            key={s.id}
            onClick={() => onSelectChat(s.id)}
            className={`w-full text-left px-3 py-2 rounded-lg text-sm truncate ${
              s.id === activeId
                ? "bg-white/20"
                : "hover:bg-white/10"
            }`}
          >
            {s.messages[0]?.text || "New conversation"}
          </button>
        ))}
      </div>
    </aside>
  );
}
