export default function PreviewText({ line, className = '' }) {
  if (!line) return null

  return (
    <svg
      viewBox={`0 0 ${line.width} ${line.height}`}
      role="img"
      aria-label={line.text}
      className={`block h-auto max-w-full min-w-0 ${className}`}
    >
      <path d={line.d} className="fill-current" />
    </svg>
  )
}
