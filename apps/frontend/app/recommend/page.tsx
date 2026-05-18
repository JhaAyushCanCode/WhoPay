'use client'
import { useState } from 'react'
import axios from 'axios'
import { Loader2, Sparkles, ChevronDown, ChevronUp, AlertTriangle } from 'lucide-react'

export default function RecommendPage() {
  const [text, setText] = useState('')
  const [loading, setLoading] = useState(false)
  const [result, setResult] = useState<any>(null)
  const [error, setError] = useState('')

  const handleRecommend = async () => {
    setLoading(true)
    setError('')
    try {
      const res = await axios.post('/api/v1/recommend', {
        transaction_text: text,
        compare_top_n: 5,
      })
      setResult(res.data)
    } catch (e: any) {
      setError(e.response?.data?.message || 'Recommendation failed')
    } finally {
      setLoading(false)
    }
  }

  return (
    <main className="max-w-4xl mx-auto py-12 px-6">
      <h1 className="text-3xl font-bold mb-2">Transaction Optimizer</h1>
      <p className="text-slate-600 mb-8">Describe your purchase and we will compute the optimal card.</p>

      <div className="flex gap-3 mb-8">
        <input
          value={text}
          onChange={e => setText(e.target.value)}
          placeholder="e.g., Booking Marriott Goa for 45000"
          className="flex-1 px-5 py-4 rounded-xl border border-slate-300 focus:ring-2 focus:ring-brand-500 outline-none text-lg"
          onKeyDown={e => e.key === 'Enter' && handleRecommend()}
        />
        <button
          onClick={handleRecommend}
          disabled={loading || !text}
          className="bg-brand-600 text-white px-8 py-4 rounded-xl font-semibold hover:bg-brand-700 disabled:opacity-50 flex items-center gap-2"
        >
          {loading ? <Loader2 className="w-5 h-5 animate-spin" /> : <Sparkles className="w-5 h-5" />}
          Analyze
        </button>
      </div>

      {error && (
        <div className="mb-6 p-4 bg-red-50 text-red-700 rounded-xl flex items-center gap-2">
          <AlertTriangle className="w-5 h-5" /> {error}
        </div>
      )}

      {result && (
        <div className="space-y-6">
          <BestCard card={result.best_card} />
          {result.alternatives?.length > 0 && (
            <div>
              <h3 className="text-lg font-semibold mb-3">Alternatives</h3>
              <div className="space-y-3">
                {result.alternatives.map((alt: any) => (
                  <AlternativeCard key={alt.card_id} card={alt} />
                ))}
              </div>
            </div>
          )}
        </div>
      )}
    </main>
  )
}

function BestCard({ card }: { card: any }) {
  const [showBreakdown, setShowBreakdown] = useState(false)
  return (
    <div className="bg-gradient-to-br from-brand-50 to-white border-2 border-brand-200 rounded-2xl p-8">
      <div className="flex items-start justify-between mb-4">
        <div>
          <span className="text-sm font-semibold text-brand-700 uppercase tracking-wide">Best Card</span>
          <h2 className="text-3xl font-bold text-slate-900 mt-1">{card.name}</h2>
          <p className="text-slate-600">{card.issuer} • {card.network}</p>
        </div>
        <div className="text-right">
          <div className="text-3xl font-bold text-brand-700">₹{Number(card.expected_value).toLocaleString()}</div>
          <div className="text-sm text-slate-600">Net Expected Benefit</div>
        </div>
      </div>

      <div className="flex flex-wrap gap-2 mb-6">
        {card.reason_codes.map((r: any) => (
          <span key={r.code} className="px-3 py-1 bg-brand-100 text-brand-800 rounded-full text-sm font-medium">
            {r.description}
          </span>
        ))}
      </div>

      <button onClick={() => setShowBreakdown(!showBreakdown)} className="flex items-center gap-1 text-brand-700 font-semibold hover:underline">
        {showBreakdown ? <ChevronUp className="w-4 h-4" /> : <ChevronDown className="w-4 h-4" />}
        {showBreakdown ? 'Hide' : 'Show'} Simulation Breakdown
      </button>

      {showBreakdown && (
        <div className="mt-4 bg-white rounded-xl border border-slate-200 overflow-hidden">
          <table className="w-full text-sm">
            <tbody>
              {Object.entries(card.simulation_breakdown).map(([key, val]: [string, any]) => (
                <tr key={key} className="border-b border-slate-100 last:border-0">
                  <td className="px-4 py-3 text-slate-600 capitalize">{key.replace(/_/g, ' ')}</td>
                  <td className="px-4 py-3 text-right font-mono font-medium">₹{Number(val).toLocaleString(undefined, {maximumFractionDigits: 2})}</td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      )}
    </div>
  )
}

function AlternativeCard({ card }: { card: any }) {
  return (
    <div className="bg-white border border-slate-200 rounded-xl p-5 flex items-center justify-between hover:shadow-md transition">
      <div>
        <h4 className="font-bold text-slate-900">{card.name}</h4>
        <p className="text-sm text-slate-600">{card.issuer} • {card.network}</p>
      </div>
      <div className="text-right">
        <div className="font-bold text-slate-900">₹{Number(card.expected_value).toLocaleString()}</div>
        <div className="text-xs text-slate-500">{card.effective_return_percent}% return</div>
      </div>
    </div>
  )
}
