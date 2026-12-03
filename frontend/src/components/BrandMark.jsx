import { useMark } from '../hooks/useMark'

export default function BrandMark({ className = '' }) {
  const mark = useMark()
  const size = mark?.size ?? 400

  return (
    <svg viewBox={`0 0 ${size} ${size}`} aria-hidden="true" className={`block shrink-0 fill-current ${className}`}>
      {mark?.paths.map((d) => <path key={d} d={d} />)}
    </svg>
  )
}
