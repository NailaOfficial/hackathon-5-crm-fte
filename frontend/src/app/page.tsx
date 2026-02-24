'use client';
import { useState } from 'react';
import LandingPage from '@/components/LandingPage';
import LeftPanel from '@/components/LeftPanel';
import SupportForm from '@/components/SupportForm';
import TickerBar from '@/components/TickerBar';
import ChatPanel from '@/components/ChatPanel';

type Page = 'landing' | 'form';

export default function Home() {
  const [page, setPage] = useState<Page>('landing');

  if (page === 'landing') {
    return (
      <>
        <LandingPage onStart={() => setPage('form')} />
        <ChatPanel />
      </>
    );
  }

  return (
    <>
      <TickerBar />
      <div className="page-wrap">
        <LeftPanel showBack onBack={() => setPage('landing')} />
        <SupportForm />
      </div>
      <ChatPanel />
    </>
  );
}
