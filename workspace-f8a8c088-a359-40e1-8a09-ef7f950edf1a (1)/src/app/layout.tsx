import type { Metadata } from "next";
import { Geist, Geist_Mono, Cinzel, Playfair_Display } from "next/font/google";
import "./globals.css";
import { Toaster } from "@/components/ui/toaster";

const geistSans = Geist({
  variable: "--font-geist-sans",
  subsets: ["latin"],
});

const geistMono = Geist_Mono({
  variable: "--font-geist-mono",
  subsets: ["latin"],
});

const cinzel = Cinzel({
  variable: "--font-cinzel",
  subsets: ["latin"],
  weight: ["400", "700", "900"],
});

const playfair = Playfair_Display({
  variable: "--font-playfair",
  subsets: ["latin"],
  weight: ["400", "700"],
  style: ["normal", "italic"],
});

export const metadata: Metadata = {
  title: "RISE A π DRAGON — AAA Web3 Dragon RPG · Pi Network",
  description: "Raise a dragon whose DNA, history, and ownership are permanently yours. A next-generation Web3 dragon raising, evolution, and battle RPG native to Pi Network.",
  keywords: ["Pi Network", "Web3", "Dragon", "RPG", "AAA Game", "NFT", "Rise a Pi Dragon"],
  authors: [{ name: "Studio Null" }],
  icons: {
    icon: "https://z-cdn.chatglm.cn/z-ai/static/logo.svg",
  },
  openGraph: {
    title: "RISE A π DRAGON — AAA Web3 Dragon RPG",
    description: "Every dragon is genetically unique, permanently owned, and bonded for life. Built for Pi Network.",
    siteName: "RISE A π DRAGON",
    type: "website",
  },
  twitter: {
    card: "summary_large_image",
    title: "RISE A π DRAGON — Playable Demo",
    description: "AAA Web3 Dragon Raising & Battle RPG · Pi Network Flagship",
  },
};

export default function RootLayout({
  children,
}: Readonly<{
  children: React.ReactNode;
}>) {
  return (
    <html lang="en" suppressHydrationWarning>
      <head>
        <link href="https://fonts.googleapis.com/css2?family=Cinzel:wght@400;700;900&family=Playfair+Display:ital,wght@0,400;0,700;1,400&family=JetBrains+Mono:wght@400;500&display=swap" rel="stylesheet" />
      </head>
      <body
        className={`${geistSans.variable} ${geistMono.variable} ${cinzel.variable} ${playfair.variable} antialiased bg-background text-foreground`}
      >
        {children}
        <Toaster />
      </body>
    </html>
  );
}
