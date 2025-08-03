import React, { useEffect, useState } from 'react';
import axios from 'axios';
import { useNavigate } from 'react-router-dom';
export const GovForm = () => {
  const [monthlyData, setMonthlyData] = useState([]);
  const [month, setMonth] = useState(new Date().getMonth() + 1);
  const [year, setYear] = useState(new Date().getFullYear());
  const [refreshKey, setRefreshKey] = useState(0);
  const [newDate, setNewDate] = useState('');
    const navigate = useNavigate();

    const ucSubmit = (e) => {
        e.preventDefault();
        // Navigate to your target page with query parameters
        navigate(`/govuc?year=${year}&month=${month}`);
    };
  const getDaysInMonth = (month, year) => new Date(year, month, 0).getDate();

  useEffect(() => {
    const fetchMonthlyData = async () => {
      try {
        const res = await axios.get(`http://localhost:8000/gov/edit/?month=${month}&year=${year}`);
        setMonthlyData(res.data || []);
      } catch (err) {
        console.error('Error loading data:', err);
      }
    };

    fetchMonthlyData();
  }, [month, year, refreshKey]);

  const handleInputChange = (date, name, value) => {
    setMonthlyData(prev =>
      prev.map(entry =>
        entry.date === date
          ? { ...entry, inputs: { ...entry.inputs, [name]: value } }
          : entry
      )
    );
  };

  const handleSubmit = async (entry) => {
    const endpoint = entry.id ? 'edit' : 'edit';
    try {
      await axios.post(`http://localhost:8000/gov/${endpoint}/`, entry);
      alert(`${entry.id ? 'Updated' : 'Created'} successfully!`);
      setRefreshKey(prev => prev + 1);
    } catch (error) {
      console.error('Error:', error);
      alert('Operation failed.');
    }
  };

  const handleDelete = async (entry) => {
    if (!entry.id) {
      setMonthlyData(prev => prev.filter(e => e.date !== entry.date));
      return;
    }

    const confirmed = window.confirm(`Are you sure you want to delete the entry for ${entry.date}?`);
    if (!confirmed) return;

    try {
      await axios.delete(`http://localhost:8000/gov/edit/${entry.id}/`);
      alert('Deleted successfully.');
      setRefreshKey(prev => prev + 1);
    } catch (error) {
      console.error('Error deleting:', error);
      alert('Failed to delete entry.');
    }
  };

  const initializeEmptyDay = (dateStr) => ({
    date: dateStr,
    inputs: Object.fromEntries(
      [...Array(30)].flatMap((_, i) => [
        [`inputG${i}`, 0],
        [`inputF${i}`, 0],
        [`inputT${i}`, 0],
      ])
    ),
  });

  const handleAddNew = () => {
    if (!newDate) return alert("Please select a date.");
    if (monthlyData.some(entry => entry.date === newDate)) {
      return alert("This date already exists.");
    }
    setMonthlyData(prev => [...prev, initializeEmptyDay(newDate)]);
    setNewDate('');
  };

  return (
    <div>
     <style>{`
        body {
          font-family: 'Segoe UI', sans-serif;
          background-color: #f9f9f9;
          color: #333;
        }
        select, input[type="date"], input[type="number"] {
          padding: 8px;
          border: 1px solid #85c7e8ff;;
          border-radius: 6px;
          font-size: 14px;
          width: 100%;
          box-sizing: border-box;
        }
        button {
          background-color: #0066cc;
          color: white;
          padding: 10px 16px;
          border: none;
          border-radius: 6px;
          font-weight: bold;
          cursor: pointer;
          transition: background-color 0.2s ease;
        }
        button:hover {
          background-color: #004d99;
        }
        table {
          border-collapse: collapse;
          width: 100%;
          margin-bottom: 40px;
        }
        th, td {
          border: 1px solid #ddd;
          padding: 8px;
          text-align: center;
        }
        th {
          background-color: #85c7e8ff;
        }

        .container {
          max-width: 1000px;
          margin: auto;
        }

        .controls-group {
          display: flex;
          flex-wrap: wrap;
          gap: 15px;
          align-items: center;
          margin-bottom: 20px;
        }

        .controls-group label {
          margin-right: 4px;
          font-weight: bold;
        }

        .controls-group select,
        .controls-group input[type="date"] {
          width: auto;
          min-width: 160px;
        }

        .controls-group form {
          display: flex;
          align-items: center;
          gap: 10px;
        }

        .add-date {
          display: flex;
          align-items: center;
          gap: 10px;
        }
      `}</style>

      <div className="container">
        <h2>Governament Report</h2>

        <div className="controls-group">
          <form id="pdfForm" method="POST" onSubmit={ucSubmit} action="/report/">
            <label>Year:</label>
            <select value={year} onChange={(e) => setYear(Number(e.target.value))}>
              {[2023, 2024, 2025, 2026].map(yr => (
                <option key={yr} value={yr}>{yr}</option>
              ))}
            </select>

            <label>Month:</label>
            <select value={month} onChange={(e) => setMonth(Number(e.target.value))}>
              {["January", "February", "March", "April", "May", "June", "July",
                "August", "September", "October", "November", "December"].map((m, i) => (
                <option key={i + 1} value={i + 1}>{m}</option>
              ))}
            </select>

            <button type="submit">Governament Montly UC</button>
            {/* <button type="submit">Download PDF</button> */}
          </form>

          <div className="add-date">
            <input
              type="date"
              value={newDate}
              onChange={(e) => setNewDate(e.target.value)}
            //   min={`${year}-${month.toString().padStart(2, '0')}-01`}
            //   max={`${year}-${month.toString().padStart(2, '0')}-${getDaysInMonth(month, year)}`}
            />
            <button type="button" onClick={handleAddNew}>Add New Entry</button>
          </div>
        </div>
      </div>

      {monthlyData.map((entry) => (
        <table key={entry.date}>
          <thead>
            <tr>
              <th rowSpan="4">ದಿನಾಂಕ</th>
              <th rowSpan="4"></th>
              {Array(10).fill().map((_, i) => {
                if (i + 1 === 6) return <th key={i} colSpan="3">1 to 5</th>;
                if (i + 1 === 7) return <th key={i} colSpan="3">6</th>;
                if (i + 1 === 8) return <th key={i} colSpan="3">7</th>;
                if (i + 1 === 9) return <th key={i} colSpan="3">6 to 7</th>;
                if (i + 1 === 10) return <th key={i} colSpan="3">1 to 7</th>;
                return <th key={i} colSpan="3">{i + 1}</th>;
              })}
            </tr>
            <tr>
              {Array(10).fill().map((_, i) => (
                <React.Fragment key={i}>
                  <th>ಗಂಡು</th>
                  <th>ಹೆಣ್ಣು</th>
                  <th>ಒಟ್ಟು</th>
                </React.Fragment>
              ))}
            </tr>
          </thead>
          <tbody>
            <tr>
              <td rowSpan="2"></td>
              <td rowSpan="2">Addmission</td>
              {[...Array(10)].map((_, i) => (
                <React.Fragment key={i}>
                  <th>11</th><th>11</th><th>22</th>
                </React.Fragment>
              ))}
            </tr>
            <tr>
              {[...Array(10)].map((_, i) => (
                <React.Fragment key={i}>
                  <td>Egg</td><td>C/B</td><td>ಒಟ್ಟು</td>
                </React.Fragment>
              ))}
            </tr>
            <tr>
              <td rowSpan="2">
                <input type="date" value={entry.date} readOnly />
              </td>
              <td>ಗಂಡು</td>
              {[...Array(30)].map((_, i) => (
                <td key={`G${i}`}>
                  <input
                    type="number"
                    name={`inputG${i}`}
                    value={entry.inputs[`inputG${i}`] || ''}
                    onChange={(e) => handleInputChange(entry.date, `inputG${i}`, e.target.value)}
                  />
                </td>
              ))}
            </tr>
            <tr>
              <td>ಹೆಣ್ಣು</td>
              {[...Array(30)].map((_, i) => (
                <td key={`F${i}`}>
                  <input
                    type="number"
                    name={`inputF${i}`}
                    value={entry.inputs[`inputF${i}`] || ''}
                    onChange={(e) => handleInputChange(entry.date, `inputF${i}`, e.target.value)}
                  />
                </td>
              ))}
            </tr>
            <tr>
              <td></td>
              <td>ಒಟ್ಟು</td>
              {[...Array(30)].map((_, i) => (
                <td key={`T${i}`}>
                  <input
                    type="number"
                    name={`inputT${i}`}
                    value={entry.inputs[`inputT${i}`] || ''}
                    onChange={(e) => handleInputChange(entry.date, `inputT${i}`, e.target.value)}
                  />
                </td>
              ))}
            </tr>
            <tr>
              <td colSpan="3">
                <button onClick={() => handleSubmit(entry)}>
                  {entry.id ? 'Save' : 'Create'}
                </button>
              </td>
              <td colSpan="27" style={{ textAlign: 'right' }}>
                <button
                  onClick={() => handleDelete(entry)}
                  style={{ backgroundColor: '#cc0000', marginLeft: '8px' }}
                >
                  Delete
                </button>
              </td>
            </tr>
          </tbody>
        </table>
      ))}
    </div>
  );
};
