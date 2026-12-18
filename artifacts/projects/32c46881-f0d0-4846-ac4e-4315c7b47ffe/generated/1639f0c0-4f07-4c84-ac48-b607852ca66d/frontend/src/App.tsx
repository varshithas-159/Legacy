import React, { useState } from 'react';
import OwnerList from './components/OwnerList';
import PetList from './components/PetList';
import PettypeList from './components/PettypeList';
import VisitList from './components/VisitList';
import SpecialtyList from './components/SpecialtyList';
import VetList from './components/VetList';

function App() {
  const [activeTab, setActiveTab] = useState<string>('owner');

  return (
    <div style={{ padding: '2rem', fontFamily: 'system-ui, sans-serif' }}>
      <h1>Modernized Application: 1639f0c0-4f07-4c84-ac48-b607852ca66d</h1>
      <p>Frontend successfully generated using React 18 & TypeScript.</p>
      <div style={{ margin: '1rem 0' }}>
          <button onClick={() => setActiveTab('owner')}>Owner</button>
          <button onClick={() => setActiveTab('pet')}>Pet</button>
          <button onClick={() => setActiveTab('pettype')}>Pettype</button>
          <button onClick={() => setActiveTab('visit')}>Visit</button>
          <button onClick={() => setActiveTab('specialty')}>Specialty</button>
          <button onClick={() => setActiveTab('vet')}>Vet</button>
      </div>
      <div>
        {activeTab === 'owner' && <OwnerList />}
        {activeTab === 'pet' && <PetList />}
        {activeTab === 'pettype' && <PettypeList />}
        {activeTab === 'visit' && <VisitList />}
        {activeTab === 'specialty' && <SpecialtyList />}
        {activeTab === 'vet' && <VetList />}
      </div>
    </div>
  );
}

export default App;