import type { Metadata } from "next";
import { Inter } from "next/font/google";
import "./globals.css";

const inter = Inter({ subsets: ["latin"], variable: "--font-inter" });

export const metadata: Metadata = {
  title: "⚽ Football Gupa – World Cup AI Betting Assistant",
  description:
    "AI-powered World Cup 2026 match analyzer. Get data-driven betting recommendations using local AI models.",
  keywords: ["World Cup 2026", "football betting", "AI assistant", "match analysis"],
};

export default function RootLayout({
  children,
}: {
  children: React.ReactNode;
}) {
  return (
    <html lang="en" className={inter.variable}>
      <body>{children}</body>
    </html>
  );
}
