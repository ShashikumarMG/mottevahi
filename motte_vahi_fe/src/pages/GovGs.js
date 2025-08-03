import React, { useEffect, useRef, useState } from 'react';
import axios from 'axios';
import html2pdf from 'html2pdf.js';
import './Gs.css';

export const GovGs = () => {
  const [reportData, setReportData] = useState([]);
  const [month, setMonth] = useState('');
  const [year, setYear] = useState('');
  const [total, setTotal] = useState();
  const printRef = useRef();

  useEffect(() => {
    const fetchReport = async () => {
      try {
        const res = await axios.get('http://localhost:8000/gov/gs/');
        setReportData(res.data.data);
        setMonth(res.data.month);
        setYear(res.data.year);
        setTotal(res.data.total);
      } catch (error) {
        console.error('Failed to fetch report data:', error);
      }
    };
    fetchReport();
  }, []);

  const handleDownloadPDF = () => {
    const element = printRef.current;
    const opt = {
      margin: 0.5,
      filename: `report-${month}-${year}.pdf`,
      image: { type: 'jpeg', quality: 0.98 },
      html2canvas: { scale: 2 },
      jsPDF: { unit: 'in', format: 'a4', orientation: 'portrait' },
    };
    html2pdf().set(opt).from(element).save();
  };

  return (
    <div>
      <button onClick={handleDownloadPDF}>Download PDF</button>
<header style={{
      display: 'flex',
      justifyContent: 'center',
      alignItems: 'center',
      padding: '10px',
      fontSize: '24px',
      fontWeight: 'bold',
      textDecoration: 'underline',
      gap: '10px'
    }}>
      <img 
        src="https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcSodrEn4E-X1aPOqtfXeVXSuNP-ynDlezFxfABaYOchV2obd-ww2zHYAoGJ5Xe9VndZ55w&usqp=CAU"
        alt="Logo"
        style={{ width: '50px', height: '50px', objectFit: 'contain' }}
      />
    </header>
      <div className="report-container" ref={printRef}>
        <h2 className="report-title">ಅಕ್ಷರ ದಾಸೋಹ ಯೋಜನೆ, ತಾಲ್ಲೂಕು ಪಂಚಾಯಿತಿ ಕಾರ್ಯಾಲಯ <b><u>ಮಧುಗಿರಿ.</u></b>  </h2>
        <h3 className="report-subtitle">
          <b><u>{year}-2026</u></b> ಸಾಲಿನ <b><u>{month}</u></b> ತಿಂಗಳ ಮೊಟ್ಟೆ ಮತ್ತು ಬಾಳೆಹಣ್ಣು ವಿತರಿಸಿದ ಮಾಸಿಕ ವರದಿ.
        </h3>

        <div className="info">
          <div>ಶಾಲೆಯ ಹೆಸರು:- <b><u> ದಬ್ಬೇಗಟ್ಟ</u></b><br /><br />ಕ್ಲಸ್ಟರ್ ಹೆಸರು:- <b><u> ದಬ್ಬೇಗಟ್ಟ</u></b></div>
          <div>ಬ್ಯಾಂಕಿನ ಹೆಸರು:- _____________<br /><br />ಖಾತೆ ಸಂಖ್ಯೆ:- _________________</div>
        </div>

        <table className="styled-table">
          <thead>
            <tr>
              <th rowSpan={2}>ಕ್ರ .ಸಂ</th>
              <th rowSpan={2}>ದಿನಾಂಕ</th>
              <th colSpan={3}>ಒಟ್ಟು ದಾಖಲಾತಿ</th>
              <th colSpan={3}>ಮೊಟ್ಟೆ ಪಡೆದ ಫಲಾನುಭವಿಗಳು</th>
              <th colSpan={3}>ಬಾಳೆಹಣ್ಣು / ಶೇಂಗಾ ಚಿಕ್ಕಿ ಪಡೆದ ಫಲಾನುಭವಿಗಳು</th>
              <th colSpan={3}>ಒಟ್ಟು ಪರಿವರ್ತನಾ ವೆಚ್ಚ (₹6/- ಪ್ರತಿ ಮಗು)</th>
            </tr>
            <tr>
              <th>1-5</th>
              <th>6-7</th>
              <th>Total</th>
              <th>1-5</th>
              <th>6-7</th>
              <th>Total</th>
              <th>1-5</th>
              <th>6-7</th>
              <th>Total</th>
              <th>1-5</th>
              <th>6-7</th>
              <th>Total</th>
            </tr>
          </thead>
          <tbody>
            {reportData.map((entry, index) => (
              <tr key={entry.date}>
                <td>{index + 1}</td>
                <td>{entry.date}</td>
                <td>{entry.entry_1_5_total}</td>
                <td>{entry.entry_6_7_total}</td>
                <td>{entry.entry_total}</td>
                <td>{entry.egg_1_5}</td>
                <td>{entry.egg_6_7}</td>
                <td>{entry.egg_total}</td>
                <td>{entry.banana_1_5}</td>
                <td>{entry.banana_6_7}</td>
                <td>{entry.banana_total}</td>
                <td>{entry.cost_1_5}</td>
                <td>{entry.cost_6_7}</td>
                <td>{entry.cost_total}</td>
              </tr>
            ))}
            {total && (
            <tr style={{ fontWeight: "bold", backgroundColor: "#f0f0f0" }}>
                <td>Total</td>
                <td></td>
                <td>{total.c_entry_1_5_total}</td>
                <td>{total.c_entry_6_7_total}</td>
                <td>{total.c_entry_total}</td>
                <td>{total.c_egg_1_5}</td>
                <td>{total.c_egg_6_7}</td>
                <td>{total.c_egg_total}</td>
                <td>{total.c_banana_1_5}</td>
                <td>{total.c_banana_6_7}</td>
                <td>{total.c_banana_total}</td>
                <td>{total.c_cost_1_5}</td>
                <td>{total.c_cost_6_7}</td>
                <td>{total.c_cost_total}</td>
            </tr>
            )}

          </tbody>
        </table>

        {/* <h3 className="section-heading">ಹಣಕಾಸಿನ ವಿವರ</h3> */}
        <br/>
          <table className="finance-table">
            <thead>
              <tr>
                <th>ಪ್ರಾಂಭಿಕ ಶಿಲ್ಕು</th>
                <th>ಬಿಡುಗಡೆ ಹಣ</th>
                <th>ಒಟ್ಟು ಮೊತ್ತ</th>
                <th>ಮೊಟ್ಟೆ ಮತ್ತು ಬಾಳೆಹಣ್ಣು ಒಟ್ಟು ಖರ್ಚು</th>
                <th>ಉಳಿಕೆ ರೂ</th>
                <th>ಕೊರತೆ ರೂ</th>
              </tr>
            </thead>
            <tbody>
              <tr>
                <td></td>
                <td></td>
                <td></td>
                <td></td>
                <td></td>
                <td></td>
              </tr>
            </tbody>
          </table>


            <div className="note-box">
            <b><u>ಸೂಚನೆ</u></b> :- ಪ್ರತಿ ತಿಂಗಳ 2 ನೇ ತಾರೀಕಿನೊಳಗೆ ಎಲ್ಲ ಮುಖ್ಯ ಶಿಕ್ಷಕರು ಕಡ್ಡಾಯವಾಗಿ ಅಕ್ಷರದಾಸೋಹ ಕಛೇರಿ. ತಾ. ಪಂ <b><u>ಮಧುಗಿರಿ</u></b> ಗೆ ಸಲ್ಲಿಸುವುದು
            </div><br/><br/><br/><br/>
             <div className="info signature-row">
  <div className="signature-left">ಮುಖ್ಯ ಅಡುಗೆಯವರ ಸಹಿ</div>
  <div className="signature-right">ಮುಖ್ಯ ಶಿಕ್ಷಕರ ಸಹಿ</div>
</div>



      </div>



    </div>
  );
};
