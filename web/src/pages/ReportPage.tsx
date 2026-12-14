import { useEffect, useState } from 'react'

import { getSummary } from '@/lib/api'
import type { Summary } from '@/lib/types'

function format(value: number, digits = 3) {
  return value.toLocaleString('pt-BR', { maximumFractionDigits: digits, minimumFractionDigits: digits })
}

export function ReportPage() {
  const [summary, setSummary] = useState<Summary | null>(null)
  const [error, setError] = useState<string | null>(null)

  useEffect(() => {
    getSummary()
      .then(setSummary)
      .catch((reason: unknown) => setError(reason instanceof Error ? reason.message : 'falha'))
  }, [])

  if (error) return <p className="px-6 py-16 text-muted">{error}</p>
  if (!summary) return <p className="px-6 py-16 text-muted">Carregando o parecer.</p>

  const { best, model } = summary

  return (
    <section className="mx-auto max-w-3xl px-6 py-14">
      <h1 className="text-4xl">Parecer</h1>
      <p className="mt-4 leading-relaxed text-muted">
        Dentro da busca, a cadeia de {best.n} sítios é o melhor retrato. O campo do menor gap
        ficou em {format(best.h_gap)} e o campo do maior alcance em {format(best.h_xi)}. A
        distância somada até h/J = 1 é {format(best.distance_to_known)}. As duas faces se
        aproximam do valor conhecido conforme a cadeia cresce.
      </p>
      <table className="mt-8 w-full text-left text-sm">
        <thead className="text-xs uppercase tracking-widest text-muted">
          <tr>
            <th className="py-2">N</th>
            <th>Gap</th>
            <th>Alcance</th>
            <th>Distância</th>
          </tr>
        </thead>
        <tbody>
          {summary.sizes.map((size) => (
            <tr key={size.n} className="border-t border-border">
              <td className="py-2">{size.n}</td>
              <td>{format(size.h_gap)}</td>
              <td>{format(size.h_xi)}</td>
              <td>{format(size.distance_to_known)}</td>
            </tr>
          ))}
        </tbody>
      </table>
      <p className="mt-8 leading-relaxed text-muted">
        A rede de largura {model.width}, treinada por {model.epochs} épocas, erra em média{' '}
        {format(model.mae_field, 4)} no campo. A regressão linear, no mesmo recorte, erra{' '}
        {format(model.baseline_mae_field, 4)}.
        {model.beats_baseline
          ? ' A rede fica com o lugar de melhor modelo.'
          : ' A rede não superou a linha, e o parecer fica com a regressão.'}
      </p>
      <p className="mt-4 leading-relaxed text-muted">
        A entropia da metade da cadeia, no estado simétrico, muda mais depressa por volta de h ={' '}
        {format(best.h_entropy_slope)}. Ela não é um terceiro máximo colado no crítico: no lado
        ordenado o estado tipo cat já carrega cerca de um bit. O texto impresso deste parecer
        está ao lado do projeto, em docs.
      </p>
      <h2 className="mt-10 text-2xl">Como a analogia relê o número</h2>
      <p className="mt-3 leading-relaxed text-muted">
        A imagem do mínimo de um átomo e a do centro de um buraco negro não acrescentam outro
        resultado. Elas ajudam a guardar o que a tabela já mostra: uma escala que encolhe, o
        gap, e outra que cresce, o alcance, próximas do mesmo campo. O fenômeno medido é o da
        cadeia no estado de menor energia.
      </p>
      <h2 className="mt-10 text-2xl">O que fica para depois</h2>
      <p className="mt-3 leading-relaxed text-muted">
        Uma cadeia maior, ou um método que não monte a matriz inteira, diria se o alcance
        continua crescendo e se as duas faces seguem se encontrando em h = 1. Também cabe medir
        a entropia num estado com a simetria já escolhida, para ver o pico logarítmico do
        crítico sem o bit do estado tipo cat.
      </p>
    </section>
  )
}
