import BrandMark from './BrandMark'

export default function MillLoader({ label = '', className = '' }) {
  return (
    <div role="status" className={`flex flex-col items-center gap-4 ${className}`}>
      <BrandMark speed="fast" className="size-12" />
      <div aria-hidden="true" className="h-1 w-32 overflow-hidden rounded-full bg-current/15">
        <div className="h-full w-1/3 rounded-full bg-current motion-safe:animate-grind" />
      </div>
      {label && <p className="text-sm text-current/60">{label}</p>}
    </div>
  )
}
