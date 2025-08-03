import React, { useState } from 'react';
import axios from 'axios';

export const MForm = () => {
  const [formData, setFormData] = useState({ date: '', inputs: {} });

  const handleInputChange = (e) => {
    const { name, value } = e.target;
    setFormData((prev) => ({
      ...prev,
      inputs: {
        ...prev.inputs,
        [name]: value
      }
    }));
  };

  const handleDateChange = (e) => {
    setFormData((prev) => ({
      ...prev,
      date: e.target.value
    }));
  };

  const handleSubmit = async () => {
    try {
      await axios.post('http://localhost:8000/edit/', formData);
      alert('Data saved successfully!');
    } catch (error) {
      alert('Error saving data');
      console.error(error);
    }
  };

  return (
    <div>
      <style>{`
        table {
          border-collapse: collapse;
          width: 100%;
        }
        th, td {
          border: 1px solid #ddd;
          padding: 8px;
          text-align: center;
        }
        th {
          background-color: #f2f2f2;
        }
        input[type="number"], input[type="date"] {
          width: 100%;
          box-sizing: border-box;
        }
        .container {
          margin-top: 20px;
        }
        button {
          padding: 8px 16px;
          background-color: #4CAF50;
          color: white;
          border: none;
          cursor: pointer;
        }
        button:hover {
          background-color: #45a049;
        }
      `}</style>

      <table>
        <thead>
          <tr>
            <th rowSpan="4">ದಿನಾಂಕ</th>
            <th rowSpan="4"></th>
            <th colSpan="3">1</th>
            <th colSpan="3">2</th>
            <th colSpan="3">3</th>
            <th colSpan="3">4</th>
            <th colSpan="3">5</th>
            <th colSpan="3">1+5</th>
            <th colSpan="3">6</th>
            <th colSpan="3">7</th>
            <th colSpan="3">6+7</th>
            <th colSpan="3">1+7</th>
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
            <td rowSpan="3">
              <input type="date" name="date" onChange={handleDateChange} />
            </td>
            <td>ಗಂಡು</td>
            {[...Array(30)].map((_, i) => (
              <td key={`m${i}`}><input onChange={handleInputChange} type="number" name={`inputG${i}`} /></td>
            ))}
          </tr>
          <tr>
            <td>ಹೆಣ್ಣು</td>
            {[...Array(30)].map((_, i) => (
              <td key={`f${i}`}><input onChange={handleInputChange} type="number" name={`inputF${i}`} /></td>
            ))}
          </tr>
          <tr>
            <td>ಒಟ್ಟು</td>
            {[...Array(30)].map((_, i) => (
              <td key={`t${i}`}><input onChange={handleInputChange} type="number" name={`inputT${i}`} /></td>
            ))}
          </tr>
          <tr>
            <td colSpan="3">
              <button onClick={handleSubmit}>Save</button>
            </td>
          </tr>
        </tbody>
      </table>
      <div className="container">
        <h2>Download Monthly Report</h2>
        <form id="pdfForm" method="POST" action="/report/">
          <label htmlFor="year">Select Year:</label>
          <select id="year" name="year" required>
            {[2023, 2024, 2025, 2026, 2027, 2028].map(year => (
              <option key={year} value={year}>{year}</option>
            ))}
          </select>

          <label htmlFor="month">Select Month:</label>
          <select id="month" name="month" required>
            {["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"].map((month, index) => (
              <option key={index + 1} value={index + 1}>{month}</option>
            ))}
          </select>

          <button type="submit">Download PDF</button>
        </form>
      </div>
      {/* <hr style={{ height: '5px', backgroundColor: 'black', border: 'none' }} />
      <h1>------------------------JANUARY ----------------</h1>
      <hr style={{ height: '5px', backgroundColor: 'black', border: 'none' }} /> */}
    </div>
  );
};
