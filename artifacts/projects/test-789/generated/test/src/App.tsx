import React, { useState } from 'react';
import ModernizedapprecordList from './components/ModernizedapprecordList';

function App() {
  const [activeTab, setActiveTab] = useState<string>('modernizedapprecord');

  return (
    <div style={{ padding: '2rem', fontFamily: 'system-ui, sans-serif' }}>
      <h1>Modernized Application: test</h1>
      <p>Frontend successfully generated using React 18 & TypeScript.</p>
      <div style={{ margin: '1rem 0' }}>
          <button onClick={() => setActiveTab('modernizedapprecord')}>Modernizedapprecord</button>
      </div>
      <div>
        {activeTab === 'modernizedapprecord' && <ModernizedapprecordList />}
      </div>
    </div>
  );
}

export default App;