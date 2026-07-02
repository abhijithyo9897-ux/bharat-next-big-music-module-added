import React from 'react';

const UniversalFourLiner = () => {
  return (
    <div className="glass-panel" style={{ gridColumn: '1 / -1' }}>
      <h3 className="title-glow" style={{ marginBottom: '16px' }}>Universal Four-Liner Matrix</h3>
      
      <div style={{ position: 'relative', height: '120px', background: 'rgba(0,0,0,0.2)', borderRadius: '8px', overflow: 'hidden' }}>
        {/* Render 4 lines */}
        {[0, 1, 2, 3].map(i => (
          <div key={i} style={{ 
            position: 'absolute', 
            top: `${20 + i * 25}px`, 
            left: '0', 
            width: '100%', 
            height: '1px', 
            background: 'rgba(255,255,255,0.1)' 
          }} />
        ))}

        {/* Simulated Shrutis / Swaras plotting */}
        <div style={{ position: 'absolute', top: '40px', left: '10%', width: '12px', height: '12px', borderRadius: '50%', background: 'var(--accent-teal)', boxShadow: '0 0 10px var(--accent-teal)' }}></div>
        <div style={{ position: 'absolute', top: '20px', left: '25%', width: '12px', height: '12px', borderRadius: '50%', background: 'var(--accent-cyan)', boxShadow: '0 0 10px var(--accent-cyan)' }}></div>
        <div style={{ position: 'absolute', top: '65px', left: '45%', width: '12px', height: '12px', borderRadius: '50%', background: '#fff', boxShadow: '0 0 10px #fff' }}></div>
        <div style={{ position: 'absolute', top: '40px', left: '60%', width: '12px', height: '12px', borderRadius: '50%', background: 'var(--accent-teal)', boxShadow: '0 0 10px var(--accent-teal)' }}></div>
        <div style={{ position: 'absolute', top: '90px', left: '80%', width: '12px', height: '12px', borderRadius: '50%', background: 'var(--accent-cyan)', boxShadow: '0 0 10px var(--accent-cyan)' }}></div>
        
        {/* Animated Playhead */}
        <div className="playhead" style={{
          position: 'absolute',
          top: 0,
          left: '0%',
          width: '2px',
          height: '100%',
          background: 'rgba(255,255,255,0.8)',
          boxShadow: '0 0 15px rgba(255,255,255,0.5)',
          animation: 'scan 4s linear infinite'
        }}></div>
      </div>
      
      <style>{`
        @keyframes scan {
          0% { left: 0%; }
          100% { left: 100%; }
        }
      `}</style>
    </div>
  );
};

export default UniversalFourLiner;
