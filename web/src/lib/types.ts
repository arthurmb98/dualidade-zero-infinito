export type CurvePoint = {
  field: number
  gap: number
  xi: number
  entropy: number
  correlation_near: number
  correlation_end: number
  magnetization_x: number
}

export type SizeResult = {
  n: number
  h_gap: number
  h_xi: number
  h_entropy_slope: number
  face_distance: number
  distance_to_known: number
  curve: CurvePoint[]
}

export type Frame = {
  field: number
  p_up: number[]
  gap: number
  xi: number
  entropy: number
  magnetization_x: number
}

export type Summary = {
  known_critical_field: number
  sizes: SizeResult[]
  best: {
    n: number
    h_gap: number
    h_xi: number
    h_entropy_slope: number
    face_distance: number
    distance_to_known: number
  }
  model: {
    mae_field: number
    mae_entropy: number
    baseline_mae_field: number
    baseline_mae_entropy: number
    beats_baseline: boolean
    width: number
    learning_rate: number
    epochs: number
    samples: number
  }
  frames: Frame[]
}

export type CaseCard = {
  id: string
  title: string
  field: string
  body: string
}

export type Simulation = Frame & {
  n: number
  display: string
}
