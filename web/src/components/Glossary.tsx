import * as Dialog from '@radix-ui/react-dialog'
import { X } from 'lucide-react'

import { Button } from '@/components/ui/button'

const terms = [
  {
    name: 'Zero absoluto',
    text: 'Neste estudo, o estado de menor energia, sem temperatura misturando os níveis. É o regime em que o gap e o alcance são medidos.',
  },
  {
    name: 'Analogia',
    text: 'A imagem do mínimo de um átomo e a do centro de um buraco negro. Servem para explicar a dualidade entre uma escala que encolhe e outra que cresce. Não são objetos do cálculo.',
  },
  {
    name: 'Face do zero',
    text: 'O gap, a diferença de energia até a primeira excitação dentro do mesmo setor de paridade. No crítico ele é o menor da curva.',
  },
  {
    name: 'Face do infinito',
    text: 'O alcance da correlação que ainda decai, depois de tirar o platô de ordem. No crítico esse alcance é o maior, e cresce com o tamanho da cadeia.',
  },
  {
    name: 'Campo fraco do desenho',
    text: 'Um campo longitudinal pequeno escolhe uma das duas faces ordenadas para os spins aparecerem alinhados. As curvas de gap e de alcance continuam as do estado simétrico.',
  },
]

export function Glossary() {
  return (
    <Dialog.Root>
      <Dialog.Trigger asChild>
        <Button variant="ghost">Definições</Button>
      </Dialog.Trigger>
      <Dialog.Portal>
        <Dialog.Overlay className="fixed inset-0 bg-black/60" />
        <Dialog.Content className="fixed left-1/2 top-1/2 w-[min(32rem,calc(100%-2rem))] -translate-x-1/2 -translate-y-1/2 rounded-2xl border border-border bg-card p-6 shadow-2xl">
          <div className="mb-4 flex items-start justify-between gap-4">
            <Dialog.Title className="font-display text-2xl">O que cada palavra mede</Dialog.Title>
            <Dialog.Close className="text-muted" aria-label="Fechar">
              <X size={18} />
            </Dialog.Close>
          </div>
          <Dialog.Description className="sr-only">
            Glossário das medidas usadas na cadeia de Ising.
          </Dialog.Description>
          <ul className="space-y-4 text-sm leading-relaxed text-muted">
            {terms.map((term) => (
              <li key={term.name}>
                <strong className="text-foreground">{term.name}. </strong>
                {term.text}
              </li>
            ))}
          </ul>
        </Dialog.Content>
      </Dialog.Portal>
    </Dialog.Root>
  )
}
