import { useEffect, useState } from 'react'
import {
  CartesianGrid,
  Legend,
  Line,
  LineChart,
  ReferenceLine,
  ResponsiveContainer,
  Tooltip,
  XAxis,
  YAxis,
} from 'recharts'

import { getSummary } from '@/lib/api'
import type { Summary } from '@/lib/types'

const palette = ['#d6a15a', '#7eb8b0', '#e7d7c1', '#c17b6b']

function format(value: number) {
  return value.toLocaleString('pt-BR', { maximumFractionDigits: 3 })
}

export function ExperimentsPage() {
  const [summary, setSummary] = useState<Summary | null>(null)
  const [error, setError] = useState<string | null>(null)

  useEffect(() => {
    getSummary()
      .then(setSummary)
      .catch((reason: unknown) => setError(reason instanceof Error ? reason.message : 'falha'))
  }, [])

  if (error) return <p className="px-6 py-16 text-muted">{error}</p>
  if (!summary) return <p className="px-6 py-16 text-muted">Carregando os experimentos.</p>

  const rows = summary.sizes[0].curve.map((point, index) => {
    const row: Record<string, number> = { field: point.field }
    for (const size of summary.sizes) {
      row[`gap_${size.n}`] = size.curve[index].gap
      row[`xi_${size.n}`] = size.curve[index].xi
      row[`entropy_${size.n}`] = size.curve[index].entropy
    }
    return row
  })

  const charts = [
    { key: 'gap', title: 'Face do zero: gap no setor par', unit: 'energia' },
    { key: 'xi', title: 'Face do infinito: alcance', unit: 'comprimento' },
    { key: 'entropy', title: 'Entropia da metade da cadeia', unit: 'bits' },
  ]

  return (
    <section className="mx-auto max-w-5xl px-6 py-14">
      <h1 className="text-4xl">Experimentos</h1>
      <p className="mt-4 max-w-2xl text-muted">
        Quatro tamanhos, o mesmo intervalo de campo. A linha tracejada marca h/J = 1. O gap
        desce e o alcance sobe em direção a ela. A cadeia de {summary.best.n} sítios é a que
        deixou as duas faces mais perto: gap em {format(summary.best.h_gap)}, alcance em{' '}
        {format(summary.best.h_xi)}.
      </p>
      <div className="mt-10 space-y-8">
        {charts.map((chart) => (
          <article key={chart.key} className="rounded-2xl border border-border bg-card p-4">
            <h2 className="px-2 text-2xl">{chart.title}</h2>
            <div className="h-72">
              <ResponsiveContainer width="100%" height="100%">
                <LineChart data={rows} margin={{ top: 16, right: 12, left: 0, bottom: 0 }}>
                  <CartesianGrid stroke="#3a342c" strokeDasharray="3 3" />
                  <XAxis dataKey="field" stroke="#a39b90" tick={{ fontSize: 12 }} />
                  <YAxis stroke="#a39b90" tick={{ fontSize: 12 }} />
                  <Tooltip
                    contentStyle={{ background: '#1c1a17', border: '1px solid #3a342c' }}
                  />
                  <Legend />
                  <ReferenceLine x={summary.known_critical_field} stroke="#a39b90" strokeDasharray="4 4" />
                  {summary.sizes.map((size, index) => (
                    <Line
                      key={size.n}
                      type="monotone"
                      dataKey={`${chart.key}_${size.n}`}
                      name={`N = ${size.n}`}
                      stroke={palette[index % palette.length]}
                      dot={false}
                      strokeWidth={2}
                    />
                  ))}
                </LineChart>
              </ResponsiveContainer>
            </div>
            <p className="px-2 text-xs text-muted">{chart.unit}</p>
          </article>
        ))}
      </div>
    </section>
  )
}
