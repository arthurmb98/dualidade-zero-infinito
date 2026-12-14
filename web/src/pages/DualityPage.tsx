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
        No estado de menor energia de uma cadeia de spins, duas escalas podem apontar para o
        mesmo lugar: o salto de energia encolhe e o alcance da influência cresce. Uma analogia
        ajuda a guardar essa dualidade antes da conta. O mínimo com que algo ainda se conta, como
        o quanto mínimo de um átomo, e o ponto em que o imenso se concentra, como o centro de um
        buraco negro, são duas imagens do mesmo desenho. Na cadeia, os papéis são o gap e o
        alcance.
      </p>
      <div className="mt-8 flex flex-wrap gap-3">
        <Button asChild>
          <Link to="/simulacao">Ver a cadeia</Link>
        </Button>
        <Glossary />
      </div>

      <div className="mt-14 grid gap-4 sm:grid-cols-3">
        {[
          ['Ordenada', 'Os vizinhos se seguram. A correlação vira um platô, uma constante. O salto de energia continua aberto.'],
          ['Crítica', 'O gap é o menor da curva e o alcance da parte que decai é o maior. As duas escalas se aproximam de h = 1.'],
          ['Desordenada', 'Cada seta obedece ao campo de fora e esquece o vizinho. O salto volta a abrir e o alcance encolhe.'],
        ].map(([title, text]) => (
          <article key={title} className="rounded-2xl border border-border bg-card/70 p-5">
            <h2 className="text-xl">{title}</h2>
            <p className="mt-2 text-sm leading-relaxed text-muted">{text}</p>
          </article>
        ))}
      </div>
      <p className="mt-10 text-sm leading-relaxed text-muted">
        O cálculo usa a cadeia periódica, o setor par do estado fundamental, e o valor conhecido
        h/J = 1. De 6 para 12 sítios, a distância somada das duas faces até 1 cai de 0,400 para
        0,175. A imagem do átomo e a do buraco negro não entram nessa conta. Elas só ajudam a
        ler, no fim, o que as curvas já mostraram: uma escala que encolhe e outra que cresce,
        próximas do mesmo campo.
      </p>
    </section>
  )
}
