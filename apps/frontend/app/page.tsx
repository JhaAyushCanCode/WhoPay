import Link from 'next/link'
import { ArrowRight, Brain, Shield, TrendingUp, BarChart3 } from 'lucide-react'

export default function Home() {
  return (
    <main className="min-h-screen">
      {/* Hero */}
      <section className="bg-gradient-to-br from-brand-900 to-brand-700 text-white py-24 px-6">
        <div className="max-w-5xl mx-auto text-center">
          <h1 className="text-5xl md:text-6xl font-bold mb-6">
            Find the Best Credit Card for Every Spend
          </h1>
          <p className="text-xl md:text-2xl text-brand-100 mb-10 max-w-3xl mx-auto">
            AI-powered decision intelligence that analyzes your profile, merchant offers, and reward structures to deliver transparent, deterministic recommendations.
          </p>
          <div className="flex flex-col sm:flex-row gap-4 justify-center">
            <Link href="/onboarding" className="inline-flex items-center gap-2 bg-white text-brand-900 px-8 py-4 rounded-xl font-semibold hover:bg-brand-50 transition">
              Get Started <ArrowRight className="w-5 h-5" />
            </Link>
            <Link href="/recommend" className="inline-flex items-center gap-2 border-2 border-white text-white px-8 py-4 rounded-xl font-semibold hover:bg-white/10 transition">
              Try Demo
            </Link>
          </div>
        </div>
      </section>

      {/* Features */}
      <section className="py-20 px-6 bg-white">
        <div className="max-w-6xl mx-auto grid md:grid-cols-3 gap-10">
          <FeatureCard
            icon={<Brain className="w-10 h-10 text-brand-600" />}
            title="Deterministic Engine"
            desc="No black-box guesses. Every recommendation is computed from auditable rules, offers, and reward simulations."
          />
          <FeatureCard
            icon={<Shield className="w-10 h-10 text-brand-600" />}
            title="Explainable AI"
            desc="LLM-generated explanations grounded strictly in structured facts—never hallucinated benefits or eligibility."
          />
          <FeatureCard
            icon={<TrendingUp className="w-10 h-10 text-brand-600" />}
            title="Transaction Optimization"
            desc="Input a purchase like 'Marriott Goa ₹45,000' and get the exact net benefit for every eligible card."
          />
          <FeatureCard
            icon={<BarChart3 className="w-10 h-10 text-brand-600" />}
            title="Analytics Dashboard"
            desc="Track recommendation effectiveness, merchant trends, and user engagement in real time."
          />
        </div>
      </section>

      {/* CTA */}
      <section className="py-20 px-6 bg-slate-50 text-center">
        <h2 className="text-3xl font-bold mb-4">Ready to optimize your spend?</h2>
        <p className="text-slate-600 mb-8 max-w-2xl mx-auto">
          Built for the Indian credit card landscape with 100+ card intelligence, dynamic offer ingestion, and knowledge graph reasoning.
        </p>
        <Link href="/recommend" className="inline-flex items-center gap-2 bg-brand-600 text-white px-8 py-4 rounded-xl font-semibold hover:bg-brand-700 transition">
          Start Optimizing <ArrowRight className="w-5 h-5" />
        </Link>
      </section>
    </main>
  )
}

function FeatureCard({ icon, title, desc }: { icon: React.ReactNode; title: string; desc: string }) {
  return (
    <div className="p-8 rounded-2xl border border-slate-100 bg-slate-50 hover:shadow-lg transition">
      <div className="mb-4">{icon}</div>
      <h3 className="text-xl font-bold mb-2">{title}</h3>
      <p className="text-slate-600 leading-relaxed">{desc}</p>
    </div>
  )
}
