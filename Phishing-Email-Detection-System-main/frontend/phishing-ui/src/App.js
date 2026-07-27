import React, { useState } from 'react';
import axios from 'axios';
import './App.css';

function App() {
  const [email, setEmail] = useState('');
  const [result, setResult] = useState(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState('');

  const checkEmail = async () => {
    if (!email.trim()) { setError('Please enter email text'); return; }
    setLoading(true); setError(''); setResult(null);
    try {
      const res = await axios.post('http://localhost:5000/predict', { email });
      setResult(res.data);
    } catch {
      setError('Cannot connect to server. Make sure Flask is running on port 5000.');
    }
    setLoading(false);
  };

  return (
    <div className='container'>
      <h1>Phishing Email Detector</h1>
      <p className='sub'>Paste an email below to check if it is safe</p>

      <textarea
        rows={8}
        placeholder='Paste email content here...'
        value={email}
        onChange={e => setEmail(e.target.value)}
        className='box'
      />

      <div className='btns'>
        <button onClick={checkEmail} disabled={loading} className='btnCheck'>
          {loading ? 'Checking...' : 'Check Email'}
        </button>

        <button
          onClick={() => { setEmail(''); setResult(null); setError(''); }}
          className='btnClear'
        >
          Clear
        </button>
      </div>

      {error && <div className='err'>{error}</div>}

      {result && (
        <div className={result.prediction === 1 ? 'res phish' : 'res safe'}>
          <h2>{result.prediction === 1 ? 'PHISHING DETECTED' : 'EMAIL IS SAFE'}</h2>
          <p>Confidence: <strong>{result.confidence}%</strong></p>
        </div>
      )}
    </div>
  );
}

export default App;