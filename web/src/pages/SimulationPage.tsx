import { useEffect, useState } from 'react'

import { Chain } from '@/components/Chain'
import { Button } from '@/components/ui/button'
import { getSummary, simulate } from '@/lib/api'
import type { Frame } from '@/lib/types'

function format(value: number) {
  return value.toLocaleString('pt-BR', { maximumFractionDigits: 3 })
}

export function SimulationPage() {
  const [frames, setFrames] = useState<Frame[]>([])
  const [index, setIndex] = useState(0)
  const [playing, setPlaying] = useState(true)
  const [live, setLive] = useState<Frame | null>(null)
  const [error, setError] = useState<string | null>(null)
  const [pending, setPending] = useState(false)

  useEffect(() => {
    getSummary()
      .then((summary) => setFrames(summary.frames))
      .catch((reason: unknown) => setError(reason instanceof Error ? reason.message : 'falha'))
  }, [])

  useEffect(() => {
    if (!playing || frames.length === 0) return
    const timer = window.setInterval(() => {
      setLive(null)
      setIndex((current) => (current + 1) % frames.length)
    }, 800)
    return () => window.clearInterval(timer)
  }, [playing, frames.length])

  const frame = live ?? frames[index]
  if (error) {
    return <p className="px-6 py-16 text-muted">{error}</p>
  }
  if (!frame) {
    return <p className="px-6 py-16 text-muted">Carregando a cadeia.</p>
  }

  async function recalculate() {
    setPending(true)
    setPlaying(false)
    try {
      const result = await simulate(frame.field, 8)
      setLive(result)
    } catch (reason) {
      setError(reason instanceof Error ? reason.message : 'falha')
    } finally {
      setPending(false)
    }
  }

  return (
    <section className="mx-auto max-w-3xl px-6 py-14">
      <h1 className="text-4xl">Simulação</h1>
      <p className="mt-4 text-muted">
        A cadeia de 8 sítios percorre o campo. Longe de 1, a fileira está ordenada ou cada
        seta esquece o vizinho. Perto de 1, o gap encolhe e o alcance cresce: é a dualidade
        que a analogia do mínimo e do imenso só ajuda a visualizar. A cor sobe com a chance
        de o spin apontar para cima. O desenho usa um campo longitudinal fraco. Gap e alcance
        vêm do estado simétrico.
      </p>
      <Chain probabilities={frame.p_up} />
      <label className="mt-2 block text-sm text-muted">
        Campo h/J: {format(frame.field)}
        <input
          className="mt-2 w-full accent-[var(--color-accent)]"
          type="range"
          min={0}
          max={frames.length - 1}
          value={live ? index : index}
          onChange={(event) => {
            setPlaying(false)
            setLive(null)
            setIndex(Number(event.target.value))
          }}
        />
      </label>
      <dl className="mt-8 grid grid-cols-3 gap-3 text-center">
        {[
          ['Gap', frame.gap],
          ['Alcance', frame.xi],
          ['Entropia', frame.entropy],
        ].map(([label, value]) => (
          <div key={String(label)} className="rounded-2xl border border-border bg-card p-4">
            <dt className="text-xs uppercase tracking-widest text-muted">{label}</dt>
            <dd className="mt-1 font-display text-2xl">{format(Number(value))}</dd>
          </div>
        ))}
      </dl>
      <div className="mt-6 flex gap-3">
        <Button onClick={() => setPlaying((current) => !current)}>
          {playing ? 'Pausar' : 'Percorrer'}
        </Button>
        <Button variant="ghost" onClick={recalculate} disabled={pending}>
          {pending ? 'Calculando' : 'Recalcular este campo'}
        </Button>
      </div>
    </section>
  )
}
