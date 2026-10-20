'use client';
import { useState, useEffect } from 'react';

type Frage = {
  id: number;
  claim: string;
  verdict: string;
  explanation: string;
};

export default function Home() {
  const [started, setStarted] = useState(false);
  const [fragen, setFragen] = useState<Frage[]>([]);
  const [index, setIndex] = useState(0);
  const [punkte, setPunkte] = useState(0);
  const [antwort, setAntwort] = useState<string | null>(null);
  const [fertig, setFertig] = useState(false);

  useEffect(() => {
    if (started) {
      fetch('http://127.0.0.1:8000/api/fact-checks/')
        .then(r => r.json())
        .then(data => setFragen(data));
    }
  }, [started]);

  const antworten = (wahl: string) => {
    const richtig = fragen[index].verdict === 'true' ? 'fakt' : 'fake';
    if (wahl === richtig) setPunkte(p => p + 10);
    else setPunkte(p => p - 5);
    setAntwort(richtig);
    setTimeout(() => {
      if (index + 1 >= fragen.length) setFertig(true);
      else { setIndex(i => i + 1); setAntwort(null); }
    }, 2000);
  };

  if (fertig) return (
    <main className="min-h-screen bg-slate-900 flex flex-col items-center justify-center text-white">
      <div className="text-8xl mb-6">🏆</div>
      <h1 className="text-5xl font-black mb-4">Spiel beendet!</h1>
      <p className="text-3xl text-yellow-400 font-bold mb-8">Punkte: {punkte}</p>
      <button onClick={() => { setStarted(false); setFertig(false); setIndex(0); setPunkte(0); setAntwort(null); }}
        className="bg-blue-600 hover:bg-blue-500 py-4 px-10 rounded-xl text-xl font-bold">
        Nochmal spielen
      </button>
    </main>
  );

  if (started && fragen.length > 0) return (
    <main className="min-h-screen bg-slate-900 flex flex-col items-center justify-center p-8 text-white">
      <div className="flex gap-8 mb-8">
        <div className="text-center">
          <p className="text-gray-400 text-sm">Punkte</p>
          <p className="text-4xl font-black text-yellow-400">{punkte}</p>
        </div>
        <div className="text-center">
          <p className="text-gray-400 text-sm">Frage</p>
          <p className="text-4xl font-black">{index + 1}/{fragen.length}</p>
        </div>
      </div>
      <div className="bg-slate-800 rounded-2xl p-8 border border-slate-700 max-w-2xl w-full mb-6">
        <h2 className="text-white text-2xl font-bold mb-8">{fragen[index].claim}</h2>
        {antwort ? (
          <div className="text-center p-6 rounded-xl bg-slate-700">
            <p className="text-2xl font-bold mb-2">{antwort === 'fakt' ? 'FAKT!' : 'FAKE!'}</p>
            <p className="text-gray-300">{fragen[index].explanation}</p>
          </div>
        ) : (
          <div className="grid grid-cols-2 gap-4">
            <button onClick={() => antworten('fakt')} className="bg-green-600 hover:bg-green-500 text-white font-bold py-6 rounded-xl text-xl">FAKT</button>
            <button onClick={() => antworten('fake')} className="bg-red-600 hover:bg-red-500 text-white font-bold py-6 rounded-xl text-xl">FAKE</button>
          </div>
        )}
      </div>
    </main>
  );

  return (
    <main className="min-h-screen bg-slate-900 flex flex-col items-center justify-center p-8 text-white">
      <div className="text-center mb-10">
        <div className="text-8xl mb-4">🔍</div>
        <h1 className="text-7xl font-black mb-3">FACT OR FAKE?</h1>
        <p className="text-blue-300 text-lg">Erkenne Fake News und lerne wie man Informationen ueberprueft.</p>
      </div>
      <button onClick={() => setStarted(true)}
        className="bg-blue-600 hover:bg-blue-500 text-white font-black py-5 px-16 rounded-2xl text-2xl">
        Spiel starten
      </button>
    </main>
  );
}
