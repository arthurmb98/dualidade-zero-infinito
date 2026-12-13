type ChainProps = {
  probabilities: number[]
}

export function Chain({ probabilities }: ChainProps) {
  return (
    <div className="flex flex-wrap items-center justify-center gap-3 py-6">
      {probabilities.map((probability, index) => {
        const lift = (probability - 0.5) * 28
        return (
          <div key={index} className="flex flex-col items-center gap-2">
            <span
              className="block h-10 w-10 rounded-full border border-foreground/20"
              style={{
                background: `color-mix(in srgb, var(--color-accent) ${Math.round(probability * 100)}%, var(--color-tide))`,
                transform: `translateY(${-lift}px)`,
              }}
              title={`sítio ${index + 1}: ${probability.toFixed(2)}`}
            />
            <span className="text-[10px] uppercase tracking-widest text-muted">{index + 1}</span>
          </div>
        )
      })}
    </div>
  )
}
