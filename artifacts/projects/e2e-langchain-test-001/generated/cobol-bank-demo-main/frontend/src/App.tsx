import React, { useState } from 'react';
import AccountList from './components/AccountList';
import CustomerList from './components/CustomerList';
import TransactionList from './components/TransactionList';

function App() {
  const [activeTab, setActiveTab] = useState<string>('account');

  return (
    <div style={{ padding: '2rem', fontFamily: 'system-ui, sans-serif' }}>
      <h1>Modernized Application: cobol-bank-demo-main</h1>
      <p>Frontend successfully generated using React 18 & TypeScript.</p>
      <div style={{ margin: '1rem 0' }}>
          <button onClick={() => setActiveTab('account')}>Account</button>
          <button onClick={() => setActiveTab('customer')}>Customer</button>
          <button onClick={() => setActiveTab('transaction')}>Transaction</button>
      </div>
      <div>
        {activeTab === 'account' && <AccountList />}
        {activeTab === 'customer' && <CustomerList />}
        {activeTab === 'transaction' && <TransactionList />}
      </div>
    </div>
  );
}

export default App;