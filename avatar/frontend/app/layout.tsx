import type { Metadata } from "next";
import { Inter } from "next/font/google";
import "./globals.css";

const inter = Inter({
  subsets: ["latin"],
  variable: "--font-inter",
  display: "swap",
});

export const metadata: Metadata = {
  title: "AI Video Avatar - Professional Voice & Video Calls",
  description: "Experience the future of communication with AI-powered video avatars. Professional voice and video calls with glassmorphic design.",
  keywords: ["AI", "Video Avatar", "Voice Call", "LiveKit", "Video Chat"],
};

export default function RootLayout({
  children,
}: Readonly<{
  children: React.ReactNode;
}>) {
  return (
    <html lang="en" className={inter.variable}>
      <body className="antialiased relative min-h-screen overflow-x-hidden">
        {/* Animated Background Elements */}
        <div className="fixed inset-0 -z-10 overflow-hidden">
          {/* Floating Gradient Orbs */}
          <div
            className="absolute -top-40 -right-40 w-80 h-80 rounded-full opacity-30"
            style={{
              background: "var(--galileo-glass-refraction-bg)",
              filter: "blur(60px)",
              animation: "float 20s ease-in-out infinite",
            }}
          />
          <div
            className="absolute -bottom-40 -left-40 w-80 h-80 rounded-full opacity-30"
            style={{
              background: "var(--galileo-glass-refraction-bg)",
              filter: "blur(60px)",
              animation: "float 25s ease-in-out infinite reverse",
            }}
          />
          <div
            className="absolute top-1/2 left-1/2 -translate-x-1/2 -translate-y-1/2 w-96 h-96 rounded-full opacity-20"
            style={{
              background: "var(--galileo-glass-refraction-bg)",
              filter: "blur(80px)",
              animation: "pulse 10s ease-in-out infinite",
            }}
          />

          {/* Glass Overlay */}
          <div
            className="absolute inset-0"
            style={{
              background: "linear-gradient(to bottom, var(--galileo-glass-subtle-bg) 0%, var(--galileo-glass-bg) 100%)",
              backdropFilter: "var(--galileo-glass-blur)",
            }}
          />
        </div>

        {/* Main Content */}
        <div className="relative z-10">
          {children}
        </div>
      </body>
    </html>
  );
}
