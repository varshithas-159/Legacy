import React, { useEffect, useState } from 'react';
import { Owner } from '../types/owner';
import { apiClient } from '../services/api';

export const OwnerList: React.FC = () => {
  const [ownerList, setOwnerList] = useState<Owner[]>([]);
  const [loading, setLoading] = useState<boolean>(true);
  const [error, setError] = useState<string | null>(null);
  const [searchQuery, setSearchQuery] = useState<string>('');
  const [isCreating, setIsCreating] = useState<boolean>(false);
  const [formData, setFormData] = useState<Partial<Owner>>({});

  const fetchRecords = async () => {
    try {
      setLoading(true);
      setError(null);
      const res = await apiClient.get('/api/owners').catch(() =>
        apiClient.get('/owners').catch(() => ({ data: [] }))
      );
      const data = Array.isArray(res.data) ? res.data : (res.data?.results || []);
      setOwnerList(data);
    } catch (err: any) {
      setError(err?.message || 'Failed to load Owner records');
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    fetchRecords();
  }, []);

  const handleCreate = async (e: React.FormEvent) => {
    e.preventDefault();
    try {
      const res = await apiClient.post('/api/owners', formData).catch(() =>
        apiClient.post('/owners/new', formData).catch(() =>
          apiClient.post('/owners', formData)
        )
      );
      if (res.data) {
        setOwnerList(prev => [...prev, res.data]);
        setFormData({});
        setIsCreating(false);
      }
    } catch (err: any) {
      alert('Error saving Owner: ' + (err?.message || 'Request failed'));
    }
  };

  const filtered = ownerList.filter(item =>
    JSON.stringify(item).toLowerCase().includes(searchQuery.toLowerCase())
  );

  return (
    <div style={{ marginTop: '1.5rem', padding: '1.5rem', border: '1px solid #e2e8f0', borderRadius: '8px', background: '#ffffff', boxShadow: '0 1px 3px rgba(0,0,0,0.1)' }}>
      <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: '1.25rem' }}>
        <div>
          <h3 style={{ margin: 0, color: '#0f172a' }}>Owner Management</h3>
          <p style={{ margin: '0.25rem 0 0 0', color: '#64748b', fontSize: '0.875rem' }}>
            Active records loaded from modernized backend API.
          </p>
        </div>
        <button
          onClick={() => setIsCreating(!isCreating)}
          style={{ padding: '0.5rem 1rem', background: isCreating ? '#64748b' : '#2563eb', color: '#fff', border: 'none', borderRadius: '6px', cursor: 'pointer', fontWeight: 500 }}
        >
          {isCreating ? 'Cancel' : '+ Add Owner'}
        </button>
      </div>

      {isCreating && (
        <form onSubmit={handleCreate} style={{ padding: '1rem', background: '#f8fafc', border: '1px solid #e2e8f0', borderRadius: '6px', marginBottom: '1.25rem' }}>
          <h4 style={{ marginTop: 0, marginBottom: '0.75rem', color: '#1e293b' }}>Create Owner</h4>
          <div style={{ display: 'grid', gridTemplateColumns: 'repeat(auto-fit, minmax(200px, 1fr))', gap: '0.75rem', marginBottom: '1rem' }}>
            <div>
              <label style={{ display: 'block', fontSize: '0.85rem', fontWeight: 600, color: '#475569', marginBottom: '0.25rem' }}>First name</label>
              <input
                type="text"
                placeholder="first_name"
                value={(formData as any)['first_name'] || ''}
                onChange={e => setFormData({ ...formData, ['first_name']: e.target.value })}
                style={{ width: '100%', padding: '0.5rem', border: '1px solid #cbd5e1', borderRadius: '4px' }}
              />
            </div>
            <div>
              <label style={{ display: 'block', fontSize: '0.85rem', fontWeight: 600, color: '#475569', marginBottom: '0.25rem' }}>Last name</label>
              <input
                type="text"
                placeholder="last_name"
                value={(formData as any)['last_name'] || ''}
                onChange={e => setFormData({ ...formData, ['last_name']: e.target.value })}
                style={{ width: '100%', padding: '0.5rem', border: '1px solid #cbd5e1', borderRadius: '4px' }}
              />
            </div>
            <div>
              <label style={{ display: 'block', fontSize: '0.85rem', fontWeight: 600, color: '#475569', marginBottom: '0.25rem' }}>Address</label>
              <input
                type="text"
                placeholder="address"
                value={(formData as any)['address'] || ''}
                onChange={e => setFormData({ ...formData, ['address']: e.target.value })}
                style={{ width: '100%', padding: '0.5rem', border: '1px solid #cbd5e1', borderRadius: '4px' }}
              />
            </div>
            <div>
              <label style={{ display: 'block', fontSize: '0.85rem', fontWeight: 600, color: '#475569', marginBottom: '0.25rem' }}>City</label>
              <input
                type="text"
                placeholder="city"
                value={(formData as any)['city'] || ''}
                onChange={e => setFormData({ ...formData, ['city']: e.target.value })}
                style={{ width: '100%', padding: '0.5rem', border: '1px solid #cbd5e1', borderRadius: '4px' }}
              />
            </div>
            <div>
              <label style={{ display: 'block', fontSize: '0.85rem', fontWeight: 600, color: '#475569', marginBottom: '0.25rem' }}>Telephone</label>
              <input
                type="text"
                placeholder="telephone"
                value={(formData as any)['telephone'] || ''}
                onChange={e => setFormData({ ...formData, ['telephone']: e.target.value })}
                style={{ width: '100%', padding: '0.5rem', border: '1px solid #cbd5e1', borderRadius: '4px' }}
              />
            </div>
          </div>
          <button type="submit" style={{ padding: '0.5rem 1.25rem', background: '#16a34a', color: '#fff', border: 'none', borderRadius: '6px', cursor: 'pointer', fontWeight: 500 }}>
            Save Record
          </button>
        </form>
      )}

      <div style={{ marginBottom: '1rem' }}>
        <input
          type="text"
          placeholder="Filter Owner records..."
          value={searchQuery}
          onChange={e => setSearchQuery(e.target.value)}
          style={{ padding: '0.5rem 0.75rem', width: '100%', maxWidth: '400px', border: '1px solid #cbd5e1', borderRadius: '6px', fontSize: '0.875rem' }}
        />
      </div>

      {loading && <p style={{ color: '#64748b' }}>Loading Owner records from backend...</p>}
      {error && <p style={{ color: '#ef4444' }}>Error: {error}</p>}

      {!loading && !error && filtered.length === 0 && (
        <div style={{ padding: '2rem', textAlign: 'center', color: '#94a3b8', background: '#f8fafc', borderRadius: '6px' }}>
          No Owner records found. Create one using the button above.
        </div>
      )}

      {!loading && filtered.length > 0 && (
        <div style={{ overflowX: 'auto' }}>
          <table style={{ width: '100%', borderCollapse: 'collapse', textAlign: 'left', fontSize: '0.875rem' }}>
            <thead>
              <tr style={{ background: '#f8fafc', color: '#475569' }}>
              <th style={{ padding: '0.75rem', borderBottom: '2px solid #cbd5e1', textTransform: 'capitalize' }}>id</th>
              <th style={{ padding: '0.75rem', borderBottom: '2px solid #cbd5e1', textTransform: 'capitalize' }}>first name</th>
              <th style={{ padding: '0.75rem', borderBottom: '2px solid #cbd5e1', textTransform: 'capitalize' }}>last name</th>
              <th style={{ padding: '0.75rem', borderBottom: '2px solid #cbd5e1', textTransform: 'capitalize' }}>address</th>
              <th style={{ padding: '0.75rem', borderBottom: '2px solid #cbd5e1', textTransform: 'capitalize' }}>city</th>
              <th style={{ padding: '0.75rem', borderBottom: '2px solid #cbd5e1', textTransform: 'capitalize' }}>telephone</th>
              </tr>
            </thead>
            <tbody>
              {filtered.map((item, idx) => (
                <tr key={idx} style={{ background: idx % 2 === 0 ? '#fff' : '#f8fafc' }}>
                <td style={{ padding: '0.75rem', borderBottom: '1px solid #e2e8f0' }}>{String((item as any)['id'] ?? '')}</td>
                <td style={{ padding: '0.75rem', borderBottom: '1px solid #e2e8f0' }}>{String((item as any)['first_name'] ?? '')}</td>
                <td style={{ padding: '0.75rem', borderBottom: '1px solid #e2e8f0' }}>{String((item as any)['last_name'] ?? '')}</td>
                <td style={{ padding: '0.75rem', borderBottom: '1px solid #e2e8f0' }}>{String((item as any)['address'] ?? '')}</td>
                <td style={{ padding: '0.75rem', borderBottom: '1px solid #e2e8f0' }}>{String((item as any)['city'] ?? '')}</td>
                <td style={{ padding: '0.75rem', borderBottom: '1px solid #e2e8f0' }}>{String((item as any)['telephone'] ?? '')}</td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      )}
    </div>
  );
};

export default OwnerList;