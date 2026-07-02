import React from 'react';

const LedgerDashboard = ({ schemaData, royalty }) => {
  if (!schemaData) {
    return (
      <div className="glass-panel flex-center" style={{ minHeight: '300px' }}>
        <p style={{ color: '#888' }}>Awaiting Master Engine Generation...</p>
      </div>
    );
  }

  return (
    <div className="glass-panel" style={{ display: 'flex', flexDirection: 'column', gap: '20px' }}>
      <h2 className="title-glow">Cryptographic IP Ledger</h2>
      
      <div style={{ background: 'rgba(0,0,0,0.3)', padding: '16px', borderRadius: '8px' }}>
        <p style={{ fontSize: '0.8rem', color: '#888', marginBottom: '4px' }}>SHA-256 Token Signature</p>
        <p style={{ fontFamily: 'monospace', color: 'var(--accent-cyan)', wordBreak: 'break-all' }}>
          {schemaData.id}
        </p>
      </div>

      <div style={{ display: 'grid', gridTemplateColumns: '1fr 1fr', gap: '16px' }}>
        <div style={{ background: 'rgba(0,0,0,0.3)', padding: '16px', borderRadius: '8px' }}>
          <p style={{ fontSize: '0.8rem', color: '#888', marginBottom: '4px' }}>Micro-Royalty Earned</p>
          <h3 style={{ color: 'var(--accent-teal)' }}>$ {royalty?.toFixed(6)}</h3>
        </div>
        
        <div style={{ background: 'rgba(0,0,0,0.3)', padding: '16px', borderRadius: '8px' }}>
          <p style={{ fontSize: '0.8rem', color: '#888', marginBottom: '4px' }}>Paninian Swara Sequence</p>
          <p style={{ color: '#fff', fontWeight: 600 }}>
            {schemaData.linguistic_taxonomy.swara_identity.sequence.join(' → ')}
          </p>
        </div>
      </div>

      <div style={{ background: 'rgba(0,0,0,0.3)', padding: '16px', borderRadius: '8px' }}>
        <p style={{ fontSize: '0.8rem', color: '#888', marginBottom: '8px' }}>Action Ledger (Dynamic EQ)</p>
        <div style={{ display: 'flex', flexDirection: 'column', gap: '8px' }}>
          {schemaData.routing_ledger.map((entry, idx) => (
            <div key={idx} style={{ display: 'flex', justifyContent: 'space-between', borderBottom: '1px solid rgba(255,255,255,0.05)', paddingBottom: '4px' }}>
              <span style={{ fontSize: '0.8rem' }}>t = {entry.collision_timestamp_ratio.toFixed(3)}</span>
              <span className="status-badge">{entry.hardware_mapping}</span>
              <span style={{ color: 'var(--accent-cyan)', fontSize: '0.9rem' }}>ΔG: {entry.gain_reduction_db.toFixed(2)} dB</span>
            </div>
          ))}
        </div>
      </div>
    </div>
  );
};

export default LedgerDashboard;
