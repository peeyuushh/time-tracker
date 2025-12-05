import { useState, useEffect } from 'react'
import axios from 'axios'
import { BarChart, Bar, XAxis, YAxis, CartesianGrid, Tooltip, Legend, ResponsiveContainer } from 'recharts'
import './index.css'

function App() {
  const [data, setData] = useState(null)
  const [loading, setLoading] = useState(true)
  const [currentDate, setCurrentDate] = useState(new Date())

  const formatDateForApi = (date) => {
    return date.toISOString().split('T')[0]
  }

  const fetchData = async () => {
    try {
      const dateStr = formatDateForApi(currentDate)
      const response = await axios.get(`/activity/${dateStr}`)
      setData(response.data)
    } catch (error) {
      console.error("Error fetching data:", error)
    } finally {
      setLoading(false)
    }
  }

  useEffect(() => {
    fetchData()
    const interval = setInterval(fetchData, 5000) // Refresh every 5 seconds
    return () => clearInterval(interval)
  }, [currentDate])

  const changeDate = (days) => {
    const newDate = new Date(currentDate)
    newDate.setDate(newDate.getDate() + days)
    setCurrentDate(newDate)
    setLoading(true)
  }

  if (loading) return <div>Loading...</div>
  if (!data) return <div>Error loading data</div>

  const formatTime = (seconds) => {
    const h = Math.floor(seconds / 3600)
    const m = Math.floor((seconds % 3600) / 60)
    return `${h}h ${m}m`
  }

  // Prepare chart data
  // We'll aggregate by hour for the chart
  const chartData = []
  const hours = {}

  data.timeline.forEach(item => {
    const date = new Date(item.timestamp)
    const hour = date.getHours()
    if (!hours[hour]) {
      hours[hour] = { name: `${hour}:00`, Active: 0, Passive: 0, Idle: 0 }
    }
    hours[hour][item.state] += item.duration
  })

  // Calculate totals from normalized data to match the graph
  let totalActiveMins = 0
  let totalPassiveMins = 0
  let totalIdleMins = 0

  for (let i = 0; i < 24; i++) {
    if (hours[i]) {
      // Convert seconds to minutes for the chart
      let activeMins = hours[i].Active / 60
      let passiveMins = hours[i].Passive / 60
      let idleMins = hours[i].Idle / 60

      const totalMins = activeMins + passiveMins + idleMins

      // Normalize if total exceeds 60 minutes (due to duplicate instances or overlaps)
      if (totalMins > 60) {
        const factor = 60 / totalMins
        activeMins *= factor
        passiveMins *= factor
        idleMins *= factor
      }

      const roundedActive = Math.round(activeMins)
      const roundedPassive = Math.round(passiveMins)
      const roundedIdle = Math.round(idleMins)

      hours[i].Active = roundedActive
      hours[i].Passive = roundedPassive
      hours[i].Idle = roundedIdle

      totalActiveMins += roundedActive
      totalPassiveMins += roundedPassive
      totalIdleMins += roundedIdle

      chartData.push(hours[i])
    }
  }

  return (
    <div className="container">
      <h1>Activity Dashboard</h1>

      <div className="date-nav" style={{ marginBottom: '20px', display: 'flex', justifyContent: 'center', alignItems: 'center', gap: '20px' }}>
        <button onClick={() => changeDate(-1)}>&lt; Previous Day</button>
        <h2 style={{ margin: 0 }}>{currentDate.toLocaleDateString()}</h2>
        <button onClick={() => changeDate(1)} disabled={formatDateForApi(currentDate) === formatDateForApi(new Date())}>Next Day &gt;</button>
      </div>

      <div className="stats-grid">
        <div className="stat-box">
          <div className="stat-label">Active Time</div>
          <div className="stat-value active">{formatTime(totalActiveMins * 60)}</div>
        </div>
        <div className="stat-box">
          <div className="stat-label">Passive Time</div>
          <div className="stat-value passive">{formatTime(totalPassiveMins * 60)}</div>
        </div>
        <div className="stat-box">
          <div className="stat-label">Idle Time</div>
          <div className="stat-value idle">{formatTime(totalIdleMins * 60)}</div>
        </div>
      </div>

      <div className="card">
        <h2>Hourly Activity (Minutes)</h2>
        <div style={{ width: '100%', height: 400 }}>
          <ResponsiveContainer>
            <BarChart data={chartData}>
              <CartesianGrid strokeDasharray="3 3" stroke="#444" />
              <XAxis
                dataKey="name"
                stroke="#888"
                label={{ value: 'Hour of Day', position: 'insideBottom', offset: -5, fill: '#888' }}
              />
              <YAxis
                stroke="#888"
                label={{ value: 'Minutes', angle: -90, position: 'insideLeft', fill: '#888' }}
              />
              <Tooltip
                contentStyle={{ backgroundColor: '#333', border: 'none' }}
                itemStyle={{ color: '#fff' }}
              />
              <Legend wrapperStyle={{ paddingTop: '10px' }} />
              <Bar dataKey="Active" stackId="a" fill="#4caf50" />
              <Bar dataKey="Passive" stackId="a" fill="#ff9800" />
              <Bar dataKey="Idle" stackId="a" fill="#f44336" />
            </BarChart>
          </ResponsiveContainer>
        </div>
      </div>
    </div>
  )
}

export default App
