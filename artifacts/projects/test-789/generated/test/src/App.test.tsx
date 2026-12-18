import React from 'react';
import { render, screen } from '@testing-library/react';
import App from './App';

test('renders modernized app title', () => {
  render(<App />);
  const linkElement = screen.getByText(/Modernized Application/i);
  expect(linkElement).toBeInTheDocument();
});
