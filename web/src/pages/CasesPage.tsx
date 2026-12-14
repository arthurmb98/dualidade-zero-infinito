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
        Três regimes da mesma cadeia. No crítico, o gap é mínimo e o alcance é máximo. Os
        campos desse caso são os que a busca encontrou. A imagem de uma escala que encolhe e
        outra que cresce só ajuda a nomear esse encontro.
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
