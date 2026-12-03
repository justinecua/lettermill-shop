import { usePreview } from '../hooks/usePreview'
import PreviewText from './PreviewText'

export default function FilmstripItem({ font, current, onSelect, className = '' }) {
  const preview = usePreview(font.slug)

  return (
    <button
      type="button"
      onClick={onSelect}
      aria-label={`Show ${font.family}`}
      aria-current={current || undefined}
      className={`flex h-16 min-w-0 flex-1 cursor-pointer items-center justify-center rounded-2xl px-3 transition-colors focus-visible:outline-2 focus-visible:outline-offset-2 focus-visible:outline-gold ${current ? 'bg-snow text-ink' : 'bg-snow/5 text-snow/60 ring-1 ring-snow/10 hover:bg-snow/10 hover:text-snow'} ${className}`}
    >
      {preview && <PreviewText line={preview.hero} className="max-h-6 w-full" />}
    </button>
  )
}
