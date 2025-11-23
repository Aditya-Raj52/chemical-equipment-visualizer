import React, { useState } from 'react';
import { Upload, BarChart3, Activity, AlertCircle } from 'lucide-react';
import { BarChart, Bar, LineChart, Line, PieChart, Pie, Cell, XAxis, YAxis, CartesianGrid, Tooltip, Legend, ResponsiveContainer } from 'recharts';

const COLORS = ['#0088FE', '#00C49F', '#FFBB28', '#FF8042', '#8884D8'];

export default function ChemicalEquipmentVisualizer() {
  const [file, setFile] = useState(null);
  const [data, setData] = useState(null);
  const [summary, setSummary] = useState(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState(null);

  const handleFileChange = (e) => {
    const selectedFile = e.target.files[0];
    if (selectedFile && selectedFile.type === 'text/csv') {
      setFile(selectedFile);
      setError(null);
    } else {
      setError('Please select a valid CSV file');
    }
  };

  const handleUpload = async () => {
    if (!file) {
      setError('Please select a file first');
      return;
    }

    setLoading(true);
    setError(null);

    try {
      // Parse CSV locally for demo
      const text = await file.text();
      const lines = text.split('\n').filter(line => line.trim());
      const headers = lines[0].split(',').map(h => h.trim());
      
      const parsedData = lines.slice(1).map(line => {
        const values = line.split(',').map(v => v.trim());
        const row = {};
        headers.forEach((header, i) => {
          row[header] = values[i];
        });
        return row;
      });

      // Calculate summary statistics
      const flowrates = parsedData.map(d => parseFloat(d.Flowrate || d.flowrate || 0)).filter(f => !isNaN(f));
      const pressures = parsedData.map(d => parseFloat(d.Pressure || d.pressure || 0)).filter(p => !isNaN(p));
      const temperatures = parsedData.map(d => parseFloat(d.Temperature || d.temperature || 0)).filter(t => !isNaN(t));

      const typeCount = {};
      parsedData.forEach(d => {
        const type = d.Type || d.type || 'Unknown';
        typeCount[type] = (typeCount[type] || 0) + 1;
      });

      const calculatedSummary = {
        total_count: parsedData.length,
        avg_flowrate: (flowrates.reduce((a, b) => a + b, 0) / flowrates.length).toFixed(2),
        avg_pressure: (pressures.reduce((a, b) => a + b, 0) / pressures.length).toFixed(2),
        avg_temperature: (temperatures.reduce((a, b) => a + b, 0) / temperatures.length).toFixed(2),
        equipment_types: typeCount
      };

      setData(parsedData);
      setSummary(calculatedSummary);
    } catch (err) {
      setError('Error parsing CSV file: ' + err.message);
    } finally {
      setLoading(false);
    }
  };

  const typeDistributionData = summary ? Object.entries(summary.equipment_types).map(([name, value]) => ({
    name,
    value
  })) : [];

  const parameterData = summary ? [
    { name: 'Avg Flowrate', value: parseFloat(summary.avg_flowrate) },
    { name: 'Avg Pressure', value: parseFloat(summary.avg_pressure) },
    { name: 'Avg Temperature', value: parseFloat(summary.avg_temperature) }
  ] : [];

  return (
    <div className="min-h-screen bg-gradient-to-br from-blue-50 to-indigo-100 p-8">
      <div className="max-w-7xl mx-auto">
        <div className="bg-white rounded-2xl shadow-xl p-8 mb-8">
          <div className="flex items-center gap-3 mb-6">
            <Activity className="w-10 h-10 text-indigo-600" />
            <h1 className="text-4xl font-bold text-gray-800">Chemical Equipment Visualizer</h1>
          </div>
          
          <p className="text-gray-600 mb-8">Upload CSV files containing equipment data to analyze parameters like flowrate, pressure, and temperature.</p>

          {/* Upload Section */}
          <div className="border-2 border-dashed border-indigo-300 rounded-xl p-8 mb-8 bg-indigo-50">
            <div className="flex flex-col items-center gap-4">
              <Upload className="w-16 h-16 text-indigo-600" />
              <h2 className="text-xl font-semibold text-gray-700">Upload Equipment Data</h2>
              
              <input
                type="file"
                accept=".csv"
                onChange={handleFileChange}
                className="block w-full max-w-md text-sm text-gray-600 file:mr-4 file:py-3 file:px-6 file:rounded-full file:border-0 file:text-sm file:font-semibold file:bg-indigo-600 file:text-white hover:file:bg-indigo-700 file:cursor-pointer"
              />
              
              {file && (
                <p className="text-sm text-green-600 font-medium">Selected: {file.name}</p>
              )}
              
              <button
                onClick={handleUpload}
                disabled={!file || loading}
                className="px-8 py-3 bg-indigo-600 text-white rounded-full font-semibold hover:bg-indigo-700 disabled:bg-gray-300 disabled:cursor-not-allowed transition-all transform hover:scale-105"
              >
                {loading ? 'Processing...' : 'Upload & Analyze'}
              </button>
            </div>
          </div>

          {error && (
            <div className="flex items-center gap-2 p-4 bg-red-50 border border-red-200 rounded-lg mb-6">
              <AlertCircle className="w-5 h-5 text-red-600" />
              <p className="text-red-700">{error}</p>
            </div>
          )}

          {/* Summary Statistics */}
          {summary && (
            <div className="grid grid-cols-1 md:grid-cols-4 gap-6 mb-8">
              <div className="bg-gradient-to-br from-blue-500 to-blue-600 rounded-xl p-6 text-white shadow-lg">
                <h3 className="text-sm font-medium opacity-90 mb-2">Total Equipment</h3>
                <p className="text-4xl font-bold">{summary.total_count}</p>
              </div>
              <div className="bg-gradient-to-br from-green-500 to-green-600 rounded-xl p-6 text-white shadow-lg">
                <h3 className="text-sm font-medium opacity-90 mb-2">Avg Flowrate</h3>
                <p className="text-4xl font-bold">{summary.avg_flowrate}</p>
              </div>
              <div className="bg-gradient-to-br from-purple-500 to-purple-600 rounded-xl p-6 text-white shadow-lg">
                <h3 className="text-sm font-medium opacity-90 mb-2">Avg Pressure</h3>
                <p className="text-4xl font-bold">{summary.avg_pressure}</p>
              </div>
              <div className="bg-gradient-to-br from-orange-500 to-orange-600 rounded-xl p-6 text-white shadow-lg">
                <h3 className="text-sm font-medium opacity-90 mb-2">Avg Temperature</h3>
                <p className="text-4xl font-bold">{summary.avg_temperature}</p>
              </div>
            </div>
          )}

          {/* Charts */}
          {summary && (
            <div className="grid grid-cols-1 lg:grid-cols-2 gap-8 mb-8">
              <div className="bg-white rounded-xl shadow-lg p-6 border border-gray-200">
                <h3 className="text-xl font-semibold mb-4 text-gray-800 flex items-center gap-2">
                  <BarChart3 className="w-6 h-6 text-indigo-600" />
                  Equipment Type Distribution
                </h3>
                <ResponsiveContainer width="100%" height={300}>
                  <PieChart>
                    <Pie
                      data={typeDistributionData}
                      cx="50%"
                      cy="50%"
                      labelLine={false}
                      label={({ name, percent }) => `${name}: ${(percent * 100).toFixed(0)}%`}
                      outerRadius={100}
                      fill="#8884d8"
                      dataKey="value"
                    >
                      {typeDistributionData.map((entry, index) => (
                        <Cell key={`cell-${index}`} fill={COLORS[index % COLORS.length]} />
                      ))}
                    </Pie>
                    <Tooltip />
                  </PieChart>
                </ResponsiveContainer>
              </div>

              <div className="bg-white rounded-xl shadow-lg p-6 border border-gray-200">
                <h3 className="text-xl font-semibold mb-4 text-gray-800 flex items-center gap-2">
                  <BarChart3 className="w-6 h-6 text-indigo-600" />
                  Average Parameters
                </h3>
                <ResponsiveContainer width="100%" height={300}>
                  <BarChart data={parameterData}>
                    <CartesianGrid strokeDasharray="3 3" />
                    <XAxis dataKey="name" />
                    <YAxis />
                    <Tooltip />
                    <Bar dataKey="value" fill="#6366f1" />
                  </BarChart>
                </ResponsiveContainer>
              </div>
            </div>
          )}

          {/* Data Table */}
          {data && (
            <div className="bg-white rounded-xl shadow-lg p-6 border border-gray-200">
              <h3 className="text-xl font-semibold mb-4 text-gray-800">Equipment Data Table</h3>
              <div className="overflow-x-auto">
                <table className="w-full">
                  <thead className="bg-indigo-600 text-white">
                    <tr>
                      {Object.keys(data[0]).map((header, i) => (
                        <th key={i} className="px-6 py-3 text-left text-sm font-semibold">
                          {header}
                        </th>
                      ))}
                    </tr>
                  </thead>
                  <tbody className="divide-y divide-gray-200">
                    {data.map((row, i) => (
                      <tr key={i} className="hover:bg-gray-50">
                        {Object.values(row).map((val, j) => (
                          <td key={j} className="px-6 py-4 text-sm text-gray-700">
                            {val}
                          </td>
                        ))}
                      </tr>
                    ))}
                  </tbody>
                </table>
              </div>
            </div>
          )}
        </div>
      </div>
    </div>
  );
}