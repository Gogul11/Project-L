import "./globals.css";
import Sidebar from "@/components/sidebar";

export default function RootLayout({
  children,
}: Readonly<{
  children: React.ReactNode;
}>) {
  return (
    <html
      lang="en"
      className='h-full'
    >
      <body className="min-h-screen flex">
        <div className="shrink-0">
          <Sidebar />
        </div>

        <main className="flex-1 overflow-auto">
          {children}
        </main>
      </body>
    </html>
  );
}
