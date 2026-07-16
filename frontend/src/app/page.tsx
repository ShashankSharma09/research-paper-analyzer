import React from 'react';

export default function Home() {
  return (
    <main className="flex min-h-screen flex-col items-center justify-center p-24 bg-zinc-50 dark:bg-zinc-950">
      <div className="z-10 max-w-5xl w-full items-center justify-between font-mono text-sm lg:flex">
        <h1 className="text-4xl font-bold tracking-tight text-zinc-900 dark:text-zinc-50">
          Research Analyzer
        </h1>
        <p className="mt-4 text-xl text-zinc-600 dark:text-zinc-400">
          Intelligent proposal evaluation and compliance tracking.
        </p>
      </div>
    </main>
  );
}
