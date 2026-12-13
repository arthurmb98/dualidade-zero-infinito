import type { CaseCard, Simulation, Summary } from '@/lib/types'

async function read<T>(path: string, init?: RequestInit): Promise<T> {
  const response = await fetch(path, init)
  if (!response.ok) {
    throw new Error(`A API respondeu ${response.status} em ${path}`)
  }
  return response.json() as Promise<T>
}

export function getSummary() {
  return read<Summary>('/api/summary')
}

export function getCases() {
  return read<CaseCard[]>('/api/cases')
}

export function simulate(field: number, n = 8) {
  return read<Simulation>('/api/simulate', {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ field, n }),
  })
}
