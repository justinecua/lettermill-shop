export default function ArrowIcon({ left = false }) {
  return (
    <svg viewBox="0 0 16 16" aria-hidden="true" className={`h-4 w-4 fill-none stroke-current stroke-[1.5] ${left ? 'rotate-180' : ''}`}>
      <path d="M2 8h11M9 4l4 4-4 4" />
    </svg>
  )
}
