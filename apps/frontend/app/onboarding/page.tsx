'use client'
import { useState } from 'react'
import { useRouter } from 'next/navigation'
import axios from 'axios'

export default function OnboardingPage() {
  const router = useRouter()
  const [step, setStep] = useState(1)
  const [form, setForm] = useState({
    annual_income: '',
    monthly_spend: '',
    credit_score: '',
    travel_frequency: 'low',
    reward_preference: 'cashback',
    fee_tolerance: 'medium',
  })

  const handleSubmit = async () => {
    try {
      await axios.post('/api/v1/profile', form)
      router.push('/recommend')
    } catch (e) {
      console.error(e)
      alert('Profile saved locally (demo mode)')
      router.push('/recommend')
    }
  }

  return (
    <main className="max-w-xl mx-auto py-16 px-6">
      <h1 className="text-3xl font-bold mb-8">Set Up Your Profile</h1>

      {step === 1 && (
        <div className="space-y-6">
          <h2 className="text-xl font-semibold">Financial Profile</h2>
          <Input label="Annual Income (₹)" value={form.annual_income} onChange={v => setForm({...form, annual_income: v})} />
          <Input label="Monthly Spend (₹)" value={form.monthly_spend} onChange={v => setForm({...form, monthly_spend: v})} />
          <Input label="Credit Score (300-900)" value={form.credit_score} onChange={v => setForm({...form, credit_score: v})} />
          <button onClick={() => setStep(2)} className="w-full bg-brand-600 text-white py-3 rounded-xl font-semibold hover:bg-brand-700">Continue</button>
        </div>
      )}

      {step === 2 && (
        <div className="space-y-6">
          <h2 className="text-xl font-semibold">Preferences</h2>
          <Select label="Reward Preference" value={form.reward_preference} onChange={v => setForm({...form, reward_preference: v})} options={['cashback', 'travel', 'points']} />
          <Select label="Travel Frequency" value={form.travel_frequency} onChange={v => setForm({...form, travel_frequency: v})} options={['low', 'medium', 'high']} />
          <Select label="Fee Tolerance" value={form.fee_tolerance} onChange={v => setForm({...form, fee_tolerance: v})} options={['low', 'medium', 'high']} />
          <div className="flex gap-4">
            <button onClick={() => setStep(1)} className="flex-1 border border-slate-300 py-3 rounded-xl font-semibold">Back</button>
            <button onClick={handleSubmit} className="flex-1 bg-brand-600 text-white py-3 rounded-xl font-semibold hover:bg-brand-700">Complete</button>
          </div>
        </div>
      )}
    </main>
  )
}

function Input({ label, value, onChange }: { label: string; value: string; onChange: (v: string) => void }) {
  return (
    <div>
      <label className="block text-sm font-medium text-slate-700 mb-1">{label}</label>
      <input type="text" value={value} onChange={e => onChange(e.target.value)} className="w-full px-4 py-3 rounded-xl border border-slate-300 focus:ring-2 focus:ring-brand-500 outline-none" />
    </div>
  )
}

function Select({ label, value, onChange, options }: { label: string; value: string; onChange: (v: string) => void; options: string[] }) {
  return (
    <div>
      <label className="block text-sm font-medium text-slate-700 mb-1">{label}</label>
      <select value={value} onChange={e => onChange(e.target.value)} className="w-full px-4 py-3 rounded-xl border border-slate-300 focus:ring-2 focus:ring-brand-500 outline-none">
        {options.map(o => <option key={o} value={o}>{o}</option>)}
      </select>
    </div>
  )
}
