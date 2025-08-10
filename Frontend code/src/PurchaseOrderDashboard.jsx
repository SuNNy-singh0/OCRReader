import React, { useState, useEffect } from "react";
import axios from "axios";
import { BarChart, Bar, XAxis, YAxis, Tooltip, ResponsiveContainer, CartesianGrid, Legend } from 'recharts';
import "./PurchaseOrderDashboard.css";

const PurchaseOrderDashboard = () => {
  const [orders, setOrders] = useState([]);
  const [file, setFile] = useState(null);
  const [date, setDate] = useState('');

  const api = axios.create({
    baseURL: "http://localhost:8080",
  });

  const fetchOrders = async () => {
    try {
      const response = await api.get("/getorder");
      setOrders(response.data);
    } catch (error) {
      console.error("Error fetching orders:", error);
    }
  };

  useEffect(() => {
    fetchOrders();
  }, []);

  const handleFileChange = (event) => {
    setFile(event.target.files[0]);
  };

  const handleUpload = async () => {
    if (!file) {
      alert("Please select a file first!");
      return;
    }

    const formData = new FormData();
    formData.append("file", file);

    try {
      await api.post("/upload", formData, {
        headers: {
          "Content-Type": "multipart/form-data",
        },
      });
      alert("File uploaded successfully!");
      fetchOrders(); // Refresh the list of orders
    } catch (error) {
      console.error("Error uploading file:", error);
      alert("Error uploading file.");
    }
  };

  const handleFilterByDate = async () => {
    if (!date) {
        alert("Please enter a date to filter.");
        return;
    }
    try {
        const response = await api.get(`/getorderbydate?date=${date}`);
        setOrders(response.data);
    } catch (error) {
        console.error("Error fetching orders by date:", error);
        setOrders([]); // Clear orders on error or if none found
    }
  };

  const clearFilter = () => {
    setDate('');
    fetchOrders();
  };

  // Aggregate orders by createddate and sum amount per day
  const chartData = Object.values(
    orders.reduce((acc, order) => {
      const date = order.createddate;
      if (!acc[date]) {
        acc[date] = { date, totalAmount: 0 };
      }
      acc[date].totalAmount += Number(order.amount) || 0;
      return acc;
    }, {})
  ).sort((a, b) => new Date(a.date) - new Date(b.date));

  return (
    <div className="podash-root-container">
      <header className="podash-header">
        <span className="podash-header-icon">🗂️</span>
        <span className="podash-header-title">Purchase Order Dashboard</span>
        <span className="podash-header-updated">Last updated: {new Date().toLocaleDateString()}</span>
      </header>
      <main className="podash-main-content">
        <section className="podash-upload-section">
          <h2 className="podash-upload-title">Upload Purchase Order</h2>
          <div className="podash-upload-box">
            <input type="file" onChange={handleFileChange} style={{ display: 'block', margin: '10px auto' }} />
            <button className="podash-upload-btn" onClick={handleUpload}>Upload File</button>
          </div>
        </section>
        <section className="podash-filter-section">
          <div className="podash-filter-bar">
            <input type="date" className="podash-filter-date" value={date} onChange={(e) => setDate(e.target.value)} />
            <button className="podash-filter-btn" onClick={handleFilterByDate}>Filter by date</button>
            <button className="podash-filter-clear" onClick={clearFilter}>Clear Filter</button>
          </div>
        </section>
        <section className="podash-orders-by-date">
          <h3 className="podash-section-title">Purchase Order Amount Per Day</h3>
          <div className="podash-bar-chart-container" style={{ width: '100%', height: 300, background: '#fff', marginBottom: 24, borderRadius: 8, padding: 16 }}>
            <ResponsiveContainer width="100%" height="100%">
              <BarChart data={chartData} margin={{ top: 20, right: 30, left: 0, bottom: 5 }}>
                <CartesianGrid strokeDasharray="3 3" />
                <XAxis dataKey="date" />
                <YAxis />
                <Tooltip />
                <Legend />
                <Bar dataKey="totalAmount" fill="#8884d8" name="Total Amount" />
              </BarChart>
            </ResponsiveContainer>
          </div>
        </section>
        <section className="podash-orders-table-section">
          <h3 className="podash-section-title">Purchase Orders</h3>
          <table className="podash-orders-table">
            <thead>
              <tr>
                <th>ID</th>
                <th>PO NUMBER</th>
                <th>DATE</th>
                <th>AMOUNT</th>
                <th>ACTIONS</th>
              </tr>
            </thead>
            <tbody>
              {orders.length > 0 ? (
                orders.map((order) => (
                  <tr key={order.id}>
                    <td className="podash-table-link">#{order.id}</td>
                    <td>{order.ordernumber}</td>
                    <td>{order.orderDate}</td>
                    <td>{order.amount?.toFixed(2)}</td>
                     <td>{order.createddate}</td>
                  </tr>
                ))
              ) : (
                <tr>
                  <td colSpan="5">No orders found.</td>
                </tr>
              )}
            </tbody>
          </table>
        </section>
      </main>
     
    </div>
  );
};

export default PurchaseOrderDashboard;
