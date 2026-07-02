import React, { useEffect, useRef, useState } from 'react';

const Visualizer = ({ audioData, audioUrl }) => {
  const canvasRef = useRef(null);
  const audioRef = useRef(null);
  const animationRef = useRef(null);
  const [isPlaying, setIsPlaying] = useState(false);
  
  // Audio context refs
  const audioCtxRef = useRef(null);
  const analyserRef = useRef(null);
  const sourceRef = useRef(null);

  useEffect(() => {
    const canvas = canvasRef.current;
    if (!canvas) return;
    const ctx = canvas.getContext('2d');
    const width = canvas.width;
    const height = canvas.height;

    const drawBackground = () => {
      ctx.clearRect(0, 0, width, height);
      ctx.fillStyle = 'rgba(0,0,0,0.2)';
      ctx.fillRect(0, 0, width, height);
      ctx.strokeStyle = 'rgba(255,255,255,0.05)';
      ctx.beginPath();
      for(let i=1; i<10; i++) {
          const x = (width / 10) * i;
          ctx.moveTo(x, 0);
          ctx.lineTo(x, height);
      }
      ctx.stroke();
    };

    const drawWaveform = (data) => {
      drawBackground();
      if (!data || data.length === 0) return;
      
      ctx.beginPath();
      ctx.strokeStyle = 'var(--accent-cyan)';
      ctx.lineWidth = 2;
      
      const sliceWidth = width * 1.0 / data.length;
      let x = 0;

      for (let i = 0; i < data.length; i++) {
        let v;
        if (data instanceof Uint8Array) {
           v = data[i] / 128.0; 
        } else {
           v = data[i] + 1; 
        }
        
        const y = (v / 2.0) * height;

        if (i === 0) {
          ctx.moveTo(x, y);
        } else {
          ctx.lineTo(x, y);
        }
        x += sliceWidth;
      }
      
      ctx.stroke();
      ctx.shadowBlur = 15;
      ctx.shadowColor = '#66fcf1';
      ctx.stroke();
      ctx.shadowBlur = 0;
    };

    const renderLoop = () => {
      if (analyserRef.current && isPlaying) {
        const dataArray = new Uint8Array(analyserRef.current.frequencyBinCount);
        analyserRef.current.getByteTimeDomainData(dataArray);
        drawWaveform(dataArray);
      }
      animationRef.current = requestAnimationFrame(renderLoop);
    };

    if (isPlaying) {
      renderLoop();
    } else if (audioData && audioData.length > 0) {
      drawWaveform(audioData);
    } else {
      drawBackground();
    }

    return () => {
      if (animationRef.current) cancelAnimationFrame(animationRef.current);
    };
  }, [audioData, isPlaying]);

  const handlePlay = () => {
    if (!audioCtxRef.current) {
      const AudioContext = window.AudioContext || window.webkitAudioContext;
      audioCtxRef.current = new AudioContext();
      analyserRef.current = audioCtxRef.current.createAnalyser();
      analyserRef.current.fftSize = 512;
      sourceRef.current = audioCtxRef.current.createMediaElementSource(audioRef.current);
      sourceRef.current.connect(analyserRef.current);
      analyserRef.current.connect(audioCtxRef.current.destination);
    }
    setIsPlaying(true);
  };

  const handlePause = () => {
    setIsPlaying(false);
  };

  return (
    <div className="glass-panel" style={{ display: 'flex', flexDirection: 'column' }}>
      <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: '16px' }}>
        <h3 className="title-glow">Real-Time FFT Collision Matrix</h3>
        <span className="status-badge animate-pulse">{isPlaying ? 'LIVE' : 'Monitoring'}</span>
      </div>
      
      {audioUrl && (
        <div style={{ marginBottom: '12px', background: 'rgba(0,0,0,0.3)', padding: '10px', borderRadius: '8px' }}>
          <audio 
            ref={audioRef} 
            src={audioUrl} 
            controls 
            onPlay={handlePlay}
            onPause={handlePause}
            onEnded={handlePause}
            style={{ width: '100%', outline: 'none' }} 
            crossOrigin="anonymous"
          />
        </div>
      )}

      <div style={{ background: '#000', borderRadius: '8px', padding: '2px', overflow: 'hidden' }}>
        <canvas 
          ref={canvasRef} 
          width={600} 
          height={200} 
          style={{ width: '100%', height: 'auto', display: 'block', borderRadius: '6px' }}
        />
      </div>
      <p style={{ marginTop: '12px', fontSize: '0.8rem', color: '#888', textAlign: 'center' }}>
        {isPlaying ? 'Live Audio FFT Ducking Visualization' : 'Simulating 10-Band Carving & Inverse-Gain Ducking'}
      </p>
    </div>
  );
};

export default Visualizer;
