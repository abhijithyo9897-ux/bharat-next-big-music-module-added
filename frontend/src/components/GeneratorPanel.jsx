import React, { useState } from 'react';

const GeneratorPanel = ({ onGenerate }) => {
  const [seed, setSeed] = useState('VITRUVIAN_SEED_01');
  const [audience, setAudience] = useState(1.5);
  const [duration, setDuration] = useState(3.5);

  const handleSubmit = (e) => {
    e.preventDefault();
    onGenerate({ seed, audience_multiplier: parseFloat(audience), duration_minutes: parseFloat(duration) });
  };

  return (
    <div className="glass-panel">
      <h2 className="title-glow" style={{ marginBottom: '20px' }}>Master Equation Generator</h2>
      
      <form onSubmit={handleSubmit} style={{ display: 'flex', flexDirection: 'column', gap: '16px' }}>
        <div>
          <label style={{ display: 'block', marginBottom: '8px', fontSize: '0.9rem', color: '#888' }}>
            Cryptographic Seed
          </label>
          <input 
            type="text" 
            className="glass-input" 
            value={seed}
            onChange={(e) => setSeed(e.target.value)}
          />
        </div>
        
        <div>
          <label style={{ display: 'block', marginBottom: '8px', fontSize: '0.9rem', color: '#888' }}>
            Audience Multiplier (Royalty Calc)
          </label>
          <input 
            type="number" 
            step="0.1"
            className="glass-input" 
            value={audience}
            onChange={(e) => setAudience(e.target.value)}
          />
        </div>

        <div>
          <label style={{ display: 'block', marginBottom: '8px', fontSize: '0.9rem', color: '#888' }}>
            Target Duration (Minutes)
          </label>
          <input 
            type="number" 
            step="0.1"
            className="glass-input" 
            value={duration}
            onChange={(e) => setDuration(e.target.value)}
          />
        </div>
        
        <button type="submit" className="premium-btn" style={{ marginTop: '10px' }}>
          Initialize Vitruvian Engine
        </button>
      </form>
    </div>
  );
};

export default GeneratorPanel;
