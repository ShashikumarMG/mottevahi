import React, { useState } from 'react';
import { useNavigate } from 'react-router-dom';

export const Home = () => {
  const navigate = useNavigate();
  const [type, setType] = useState('');

  const handleSubmit = () => {
    if (!type) {
      alert("Please select a type");
      return;
    }

    if (type === 'APF') {
      navigate('/apf');
    } else if (type === 'Government') {
      navigate('/government');
    }
  };

  return (
    <div style={styles.container}>
      <h2 style={styles.heading}>Select Type</h2>

      <div style={styles.fieldRow}>
        <label>Type:</label>
        <select value={type} onChange={(e) => setType(e.target.value)}>
          <option value="">Select</option>
          <option value="APF">APF</option>
          <option value="Government">Government</option>
        </select>
      </div>

      <button style={styles.button} onClick={handleSubmit}>Go</button>
    </div>
  );
};

const styles = {
  container: {
    maxWidth: '400px',
    margin: '40px auto',
    padding: '20px',
    border: '1px solid #ddd',
    borderRadius: '10px',
    fontFamily: 'Arial, sans-serif',
  },
  heading: {
    textAlign: 'center',
    marginBottom: '20px',
  },
  fieldRow: {
    marginBottom: '15px',
    display: 'flex',
    justifyContent: 'space-between',
    alignItems: 'center',
  },
  button: {
    padding: '8px 16px',
    width: '100%',
    backgroundColor: '#007BFF',
    color: '#fff',
    border: 'none',
    borderRadius: '6px',
    cursor: 'pointer',
  }
};
