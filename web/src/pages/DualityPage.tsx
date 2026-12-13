import { Link } from 'react-router-dom'

import { Glossary } from '@/components/Glossary'
import { Button } from '@/components/ui/button'

export function DualityPage() {
  return (
    <section className="mx-auto max-w-3xl px-6 py-16">
      <p className="text-xs uppercase tracking-[0.22em] text-accent">Arthur Moura Barbosa</p>
      <h1 className="mt-4 text-4xl leading-tight sm:text-5xl">
        O zero absoluto como face do infinito
      </h1>
      <p className="mt-6 text-lg leading-relaxed text-muted">
        No estado de menor energia da cadeia de Ising com campo transverso, há um ponto em que
        o gap vai a zero e o alcance da correlação vai ao infinito. As duas medidas descrevem o
        mesmo lugar. Uma é a face do zero. A outra é a face do infinito.
      </p>
      <div className="mt-8 flex flex-wrap gap-3">
        <Button asChild>
          <Link to="/simulacao">Ver a cadeia</Link>
        </Button>
        <Glossary />
      </div>
      <div className="mt-14 grid gap-4 sm:grid-cols-3">
        {[
          ['Ordenada', 'Os vizinhos se seguram. A correlação vira um platô, uma constante.'],
          ['Crítica', 'O gap é mínimo e o alcance da parte que decai é máximo.'],
          ['Desordenada', 'O campo manda. A memória do vizinho acaba em poucos sítios.'],
        ].map(([title, text]) => (
          <article key={title} className="rounded-2xl border border-border bg-card/70 p-5">
            <h2 className="text-xl">{title}</h2>
            <p className="mt-2 text-sm leading-relaxed text-muted">{text}</p>
          </article>
        ))}
      </div>
      <p className="mt-10 text-sm leading-relaxed text-muted">
        A frase não diz que o número zero é o número infinito. Diz que, neste modelo, o
        desaparecimento de uma escala e o estouro da outra acontecem juntos. O cálculo usa a
        cadeia periódica, o setor par do estado fundamental, e o valor conhecido h/J = 1 como
        referência.
      </p>
    </section>
  )
}
