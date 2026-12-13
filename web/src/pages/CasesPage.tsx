import { useEffect, useState } from 'react'

import { getCases } from '@/lib/api'
import type { CaseCard } from '@/lib/types'

export function CasesPage() {
  const [cases, setCases] = useState<CaseCard[]>([])
  const [error, setError] = useState<string | null>(null)

  useEffect(() => {
    getCases()
      .then(setCases)
      .catch((reason: unknown) => setError(reason instanceof Error ? reason.message : 'falha'))
  }, [])

  if (error) return <p className="px-6 py-16 text-muted">{error}</p>

  return (
    <section className="mx-auto max-w-3xl px-6 py-14">
      <h1 className="text-4xl">Casos</h1>
      <p className="mt-4 text-muted">
        O mesmo hamiltoniano, três jeitos de a cadeia se organizar. O caso crítico usa os campos
        que a busca de fato encontrou.
      </p>
      <div className="mt-10 space-y-4">
        {cases.map((item) => (
          <article key={item.id} className="rounded-2xl border border-border bg-card p-6">
            <p className="text-xs uppercase tracking-[0.18em] text-accent">{item.field}</p>
            <h2 className="mt-2 text-3xl">{item.title}</h2>
            <p className="mt-3 leading-relaxed text-muted">{item.body}</p>
          </article>
        ))}
      </div>
    </section>
  )
}
