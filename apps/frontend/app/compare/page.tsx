'use client'
import { useState } from 'react'
import axios from 'axios'
import { Loader2, Scale } from 'lucide-react'

export default function ComparePage() {
  const [text, setText] = useState('')
  const [cards, setCards] = useState('')
  const [result, setResult] = useState<any>(null)
  const [loading, setLoading] = useState(false)

  const handleCompare = async () => {
    setLoading(true)
    const cardList = cards.split(',').map(c => c.trim()).filter(Boolean)
    try {
      const res = await axios.post('/api/v1/simulate', {
        cards: cardList,
        transaction_text: text,
      })
      setResult(res.data)
    } catch (e) {
      alert('Simulation failed')
    } finally {
      setLoading(false)
    }
  }

  return (
    <main className="max-w-4xl mx-auto py-12 px-6">
      <h1 className="text-3xl font-bold mb-2 flex items-center gap-2"><Scale className="w-8 h-8" /> Card Comparison</h1>
      <p className="text-slate-600 mb-8">Compare specific cards head-to-head for a transaction.</p>

      <div className="space-y-4 mb-8">
        <input value={text} onChange={e => setText(e.target.value)} placeholder="Transaction text, e.g., Flight to Bali 65000" className="w-full px-5 py-4 rounded-xl border border-slate-300 focus:ring-2 focus:ring-brand-500 outline-none" />
        <input value={cards} onChange={e => setCards(e.target.value)} placeholder="Card names, comma separated, e.g., Axis Atlas, Amex Platinum Travel" className="w-full px-5 py-4 rounded-xl border border-slate-300 focus:ring-2 focus:ring-brand-500 outline-none" />
        <button onClick={handleCompare} disabled={loading} className="bg-brand-600 text-white px-8 py-3 rounded-xl font-semibold hover:bg-brand-700 disabled:opacity-50 flex items-center gap-2">
          {loading ? <Loader2 className="w-5 h-5 animate-spin" /> : 'Compare'}
        </button>
      </div>

      {result && (
        <div className="space-y-4">
          {result.results.map((r: any) => (
            <div key={r.card_id} className="bg-white border border-slate-200 rounded-xl p-6">
              <div className="flex justify-between items-start mb-4">
                <div>
                  <h3 className="text-xl font-bold">{r.name}</h3>
                  <p className="text-slate-600">{r.issuer}</p>
                </div>
                <div className="text-right">
                  <div className="text-2xl font-bold text-brand-700">₹{Number(r.expected_value).toLocaleString()}</div>
                  <div className="text-sm text-slate-600">Net Value</div>
                </div>
              </div>
              <div className="grid grid-cols-2 md:grid-cols-4 gap-4 text-sm">
                <Metric label="Annual Fee" value={`₹${Number(r.annual_fee).toLocaleString()}`} />
                <Metric label="Forex Markup" value={`${r.forex_markup}%`} />
                <Metric label="Return" value={`${r.effective_return_percent}%`} />
                <Metric label="Reasons" value={r.reason_codes.map((c: any) => c.code).join(', ')} />
              </div>
            </div>
          ))}
        </div>
      )}
    </main>
  )
}

function Metric({ label, value }: { label: string; value: string }) {
  return (
    <div className="bg-slate-50 rounded-lg p-3">
      <div className="text-slate-500 text-xs uppercase">{label}</div>
      <div className="font-semibold text-slate-900">{value}</div>
    </div>
  )
}
