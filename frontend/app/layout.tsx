import type { Metadata } from 'next';
import './globals.css';

export const metadata: Metadata = {
  title: 'TechFlow Support - Customer Support Portal',
  description: 'Submit support requests and get help from TechFlow support team',
};

export default function RootLayout({
  children,
}: {
  children: React.ReactNode;
}) {
  return (
    <html lang="en">
      <body>{children}</body>
    </html>
  );
}
