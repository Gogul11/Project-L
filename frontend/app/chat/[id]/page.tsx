// app/chat/[id]/page.tsx
import ChatPageComponent from "@/components/chatpage";

export default async function ChatPage({
  params,
}: {
  params: Promise<{ id: string }>;
}) {
  const { id } = await params;

  return <ChatPageComponent id={id} />;
}