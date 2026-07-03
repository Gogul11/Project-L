"use client";

import { get_chat_messages, post_message } from "@/api/chat_api";
import { useEffect, useState, useRef } from "react";
import Markdown from "react-markdown";
import remarkGfm from "remark-gfm";

interface ChatPageProps {
  id: string;
}

export default function ChatPageComponent({ id }: ChatPageProps) {
  const [chatMessages, setChatMessages] = useState<Array<Array<any>>>([]);
  const [prompt, setPrompt] = useState<string>("")
  const [loading, setLoading] = useState(false);
  const scrollRef = useRef<HTMLDivElement>(null)

  useEffect(() => {
    const fetchChatMessage = async (chat_id: string) => {
      const response = await get_chat_messages(chat_id);

      if (!response || !response.success) {
        console.warn("Error in fetching the chat messages");
        return;
      }

      setChatMessages(response.message);
    };

    fetchChatMessage(id);
  }, [id]);

  useEffect(() => {
    scrollRef.current?.scrollIntoView({
      behavior: "smooth",
    });
  }, [chatMessages, loading]);

  const handleInput = (e: React.FormEvent<HTMLTextAreaElement>) => {
    const target = e.currentTarget;
    target.style.height = "0px";
    target.style.height = `${Math.min(target.scrollHeight, 250)}px`;
    setPrompt(target.value)
  };

  const handleKeyDown = (
      e: React.KeyboardEvent<HTMLTextAreaElement>
    ) => {
      if (e.key === "Enter" && !e.shiftKey) {
        e.preventDefault();
        handle_message_send(prompt, id);
      }
    };

  const handle_message_send = async (query : string, chat_id : string) => {
    const text = query.trim()
    setPrompt("");

    if(!text) return

    setLoading(true);

    let userMessage = [
      chatMessages.length + 1,
      text,
      id,
      "user",
      new Date().toISOString()
    ]
    setChatMessages((prev) => [...prev, userMessage]);  

    const data = await post_message(text, chat_id)

    setLoading(false);
    if (!data || !data.status) {
      console.warn("Error in fetching the chat messages");
      return;
    }

    // console.log(data)
    let assistantMessage = [
      chatMessages.length + 1,
      data.message,
      id,
      "assistant",
      new Date().toISOString()
    ]
    setChatMessages((prev) => [...prev, assistantMessage]);  
  }

  return (
   <main className="min-h-screen bg-[var(--bg-primary)] text-[var(--text-primary)]">
      <div className="mx-auto flex h-screen flex-col">
        {/* message */}
        <div className="flex-1 overflow-y-auto bg-[var(--bg-primary)] px-8 py-8">
            <div className="mx-auto max-w-6xl space-y-6">
              {chatMessages.map((message, idx) => {
                const isUser = message[3] === "user";

                return (
                  <div
                    key={idx}
                    className={`flex ${
                      isUser ? "justify-end" : "justify-start"
                    }`}
                  >
                    <div
                      className={`max-w-4xl rounded-2xl px-6 py-5 transition-all duration-300 ${
                        isUser
                          ? `
                            bg-[var(--purple)]
                            text-white
                            rounded-br-md
                          `
                          : `
                            bg-[var(--bg-secondary)]
                            border
                            border-[var(--purple-dark)]
                            text-[var(--text-primary)]
                            rounded-bl-md
                          `
                      }`}
                    >
                      <div className="whitespace-pre-wrap break-words leading-6 text-[15px] text-[var(--text-primary)]">
                        <Markdown remarkPlugins={[remarkGfm]}>{message[1]}</Markdown>
                      </div>
                    
                    </div>
                  </div>
                );
              })}
              {loading && (
                  <div className="flex justify-start">
                    <div
                      className="
                        rounded-2xl
                        rounded-bl-md
                        border
                        border-[var(--purple-dark)]
                        bg-[var(--bg-secondary)]
                        px-6
                        py-4
                      "
                    >
                      <div className="flex gap-2">
                        <span className="h-2 w-2 animate-bounce rounded-full bg-[var(--purple)]" />
                        <span
                          className="h-2 w-2 animate-bounce rounded-full bg-[var(--purple)]"
                          style={{ animationDelay: "0.2s" }}
                        />
                        <span
                          className="h-2 w-2 animate-bounce rounded-full bg-[var(--purple)]"
                          style={{ animationDelay: "0.4s" }}
                        />
                      </div>
                    </div>
                  </div>
                )}
              <div ref={scrollRef}/>
            </div>
        </div>
        {/* input */}
        <footer className="p-4">
          <div className="mx-auto flex max-w-5xl items-center gap-3">
            <textarea
              className="flex-1
                  resize-none
                  rounded-lg
                  border
                  border-[var(--border)]
                  bg-[var(--bg-tertiary)]
                  px-4
                  py-2.5
                  text-[var(--text-primary)]
                  placeholder:text-[var(--text-muted)]
                  outline-none
                  transition
                  focus:border-[var(--purple)]
                  min-h-[44px]
                  max-h-[200px]
                  overflow-y-auto"
              rows={1}
              value={prompt}
              onInput={handleInput}
              onKeyDown={handleKeyDown}
              placeholder="Type your message..."
            />
            <button
              disabled={loading}
              className="rounded-lg
                bg-[var(--purple-dark)]
                px-5
                py-2.5
                font-medium
                text-white
                transition
                hover:bg-[var(--purple-dark)]
              "
              onClick={() => handle_message_send(prompt, id)}
            >
              {loading ? "...." : "Send"}
            </button>
          </div>
        </footer>
      </div>
    </main>
  );
}