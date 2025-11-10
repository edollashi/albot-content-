import React, { useState, useEffect } from 'react';

const BACKEND_URL = process.env.REACT_APP_BACKEND_URL || import.meta.env.REACT_APP_BACKEND_URL;

const TestEnhancedAPI = () => {
  const [result, setResult] = useState('Testing...');
  
  useEffect(() => {
    testAPI();
  }, []);
  
  const testAPI = async () => {
    try {
      const url = `${BACKEND_URL}/api/school/enhanced-lessons?subject_id=math&grade=2`;
      console.log('Testing URL:', url);
      
      const response = await fetch(url);
      console.log('Response status:', response.status);
      
      const data = await response.json();
      console.log('Data:', data);
      
      setResult(JSON.stringify(data, null, 2));
    } catch (error) {
      console.error('Error:', error);
      setResult(`Error: ${error.message}`);
    }
  };
  
  return (
    <div style={{padding: '20px', backgroundColor: 'white'}}>
      <h1>Enhanced Lessons API Test</h1>
      <p>Backend URL: {BACKEND_URL}</p>
      <button onClick={testAPI}>Test Again</button>
      <pre style={{backgroundColor: '#f5f5f5', padding: '10px', overflow: 'auto', maxHeight: '500px'}}>
        {result}
      </pre>
    </div>
  );
};

export default TestEnhancedAPI;
