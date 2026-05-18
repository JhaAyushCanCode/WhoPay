'use client'
import { BarChart, Bar, XAxis, YAxis, Tooltip, ResponsiveContainer, PieChart, Pie, Cell } from 'recharts'

const merchantData = [
  { name: 'Marriott', count: 120 },
  { name: 'Amazon', count: 340 },
  { name: 'Indigo', count: 180 },
  { name: 'Zomato', count: 210 },
  { name: 'Taj', count: 95 },
]

const cardData = [
  { name: 'HDFC Infinia', value: 30 },
  { name: 'Axis Atlas', value: 25 },
  { name: 'Amex Platinum', value: 20 },
  { name: 'SBI Cashback', value: 15 },
  { name: 'Others', value: 10 },
]

const COLORS = ['#0ea5e9', '#6366f1', '#8b5cf6', '#ec4899', '#94a3b8']

export default function DashboardPage() {
  return (
    <main className="max-w-6xl mx-auto py-12 px-6">
      <h1 className="text-3xl font-bold mb-8">Analytics Dashboard</h1>

      <div className="grid md:grid-cols-3 gap-6 mb-8">
        <StatCard title="Total Recommendations" value="12,450" />
        <StatCard title="Avg Expected Savings" value="₹3,240" />
        <StatCard title="Top Category" value="Travel" />
      </div>

      <div className="grid md:grid-cols-2 gap-8">
        <div className="bg-white p-6 rounded-2xl border border-slate-200">
          <h3 className="text-lg font-semibold mb-4">Top Merchants</h3>
          <ResponsiveContainer width="100%" height={250}>
            <BarChart data={merchantData}>
              <XAxis dataKey="name" />
              <YAxis />
              <Tooltip />
              <Bar dataKey="count" fill="#0ea5e9" radius={[4, 4, 0, 0]} />
            </BarChart>
          </ResponsiveContainer>
        </div>

        <div className="bg-white p-6 rounded-2xl border border-slate-200">
          <h3 className="text-lg font-semibold mb-4">Top Recommended Cards</h3>
          <ResponsiveContainer width="100%" height={250}>
            <PieChart>
              <Pie data={cardData} cx="50%" cy="50%" outerRadius={80} dataKey="value" label>
                {cardData.map((entry, index) => (
                  <Cell key={`cell-${index}`} fill={COLORS[index % COLORS.length]} />
                ))}
              </Pie>
              <Tooltip />
            </PieChart>
          </ResponsiveContainer>
        </div>
      </div>
    </main>
  )
}

function StatCard({ title, value }: { title: string; value: string }) {
  return (
    <div className="bg-white p-6 rounded-2xl border border-slate-200">
      <div className="text-slate-500 text-sm mb-1">{title}</div>
      <div className="text-3xl font-bold text-slate-900">{value}</div>
    </div>
  )
}
