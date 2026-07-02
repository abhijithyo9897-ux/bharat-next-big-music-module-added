import React, { useState } from 'react';
import GeneratorPanel from './components/GeneratorPanel';
import Visualizer from './components/Visualizer';
import LedgerDashboard from './components/LedgerDashboard';
import UniversalFourLiner from './components/UniversalFourLiner';
import './index.css';

function App() {
  const [schemaData, setSchemaData] = useState(null);
  const [royalty, setRoyalty] = useState(null);
  const [audioData, setAudioData] = useState([]);
  const [audioUrl, setAudioUrl] = useState(null);
  const [isGenerating, setIsGenerating] = useState(false);
  const [error, setError] = useState(null);

  const handleGenerate = async (params) => {
    setIsGenerating(true);
    setError(null);
    try {
      const response = await fetch('http://localhost:8000/generate', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify(params)
      });
      
      const data = await response.json();
      
      if (response.ok) {
        setSchemaData(data.schema);
        setRoyalty(data.micro_royalty_computed);
        setAudioData(data.audio_visualization_data);
        if (data.audio_url) setAudioUrl(data.audio_url);
      } else {
        setError(data.detail || "Generation failed.");
      }
    } catch (err) {
      setError("Failed to connect to Master Engine.");
    } finally {
      setIsGenerating(false);
    }
  };

  return (
    <div style={{ padding: '40px 20px', maxWidth: '1200px', margin: '0 auto' }}>
      <header style={{ textAlign: 'center', marginBottom: '40px' }}>
        <h1 className="title-glow" style={{ fontSize: '3rem', marginBottom: '8px' }}>
          Bharat Next Big Music
        </h1>
        <p style={{ color: 'var(--accent-teal)', fontSize: '1.1rem', letterSpacing: '0.05em' }}>
          INFINITE PERMUTATION ENGINE
        </p>
      </header>

      {error && (
        <div style={{ background: 'rgba(255,50,50,0.1)', color: '#ff6b6b', padding: '16px', borderRadius: '8px', marginBottom: '24px', textAlign: 'center', border: '1px solid rgba(255,50,50,0.3)' }}>
          {error}
        </div>
      )}

      <div className="grid-layout">
        <div style={{ display: 'flex', flexDirection: 'column', gap: '24px' }}>
          <GeneratorPanel onGenerate={handleGenerate} />
          {isGenerating ? (
             <div className="glass-panel flex-center" style={{ minHeight: '200px' }}>
               <div className="title-glow animate-pulse">Calculating Golden Ratio & FFT...</div>
             </div>
          ) : (
            <Visualizer audioData={audioData} audioUrl={audioUrl} />
          )}
        </div>
        
        <LedgerDashboard schemaData={schemaData} royalty={royalty} />
        
        <UniversalFourLiner />
      </div>
    </div>
  );
}

export default App;
