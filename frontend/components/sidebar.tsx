"use client";

import Link from "next/link";
import { useEffect, useState } from "react";
import { create_new_chat, get_chats } from "@/api/chat_api";
import  { usePathname, useRouter } from "next/navigation";

const Sidebar = () => {
	const [chats, setChats] = useState<any[]>([]);
	const router = useRouter()
	const pathname = usePathname()

	useEffect(() => {
		const fetchChats = async () => {
		const res = await get_chats();

		if (!res || !res.success) {
			console.warn("Error fetching chats");
			return;
		}

		setChats(res.chats);
		};

		fetchChats();
	}, []);

	const create_chat = async () => {
		const data = await create_new_chat()

		if(!data || !data.success){
			console.warn("Error in fetching the chat messages");
			return;
		}

		const newChat = [data.chat_id, "New L"]
		// console.log(data, newChat)
		setChats(prev => [...prev, newChat])
		router.push(`/chat/${data.chat_id}`)
	}

  return (
    <aside className="flex h-screen w-72 flex-col border-r border-[var(--border)] bg-[var(--bg-secondary)]">
      {/* Header */}
      <div className="border-b border-[var(--border)] p-5">
        <h2 className="text-lg font-semibold text-[var(--purple-light)]">
          Chats
        </h2>

        <button
          className="mt-4
            w-full
            rounded-lg
            bg-[var(--purple)]
            px-4
            py-2
            text-sm
            font-medium
            text-white
            transition
            hover:bg-[var(--purple-dark)]
          "
			onClick={() => create_chat()}
        >
          New Chat
        </button>
      </div>

      {/* Chat List */}
      <div className="flex-1 overflow-y-auto p-3">
        {chats.length === 0 ? (
          <p className="mt-8 text-center text-sm text-[var(--text-muted)]">
            No chats available
          </p>
        ) : (
          <div className="space-y-2">
            {[...chats].reverse().map((chat) => {
				const active = pathname === `/chat/${chat[0]}`        
				return (
					<Link
					key={chat[0]}
					href={`/chat/${chat[0]}`}
					className={`block
						rounded-lg
						px-4
						py-3
						text-sm
						transition-colors

						${
						active
							? "bg-[var(--purple)] text-white"
							: "text-[var(--text-secondary)] hover:bg-[var(--bg-tertiary)] hover:text-white"
						}
					`}
					>
					<p className="truncate">{chat[1]}</p>
					</Link>
				);
            })}
          </div>
        )}
      </div>
    </aside>
  );
};

export default Sidebar;