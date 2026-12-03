import { SHOWCASE } from '../constants/shop'
import { useCarousel } from '../hooks/useCarousel'
import { usePreview } from '../hooks/usePreview'
import ArrowIcon from './ArrowIcon'
import FilmstripItem from './FilmstripItem'
import PreviewText from './PreviewText'

const TEXT_BUTTON =
  'inline-flex min-h-11 min-w-0 cursor-pointer items-center gap-2 text-sm font-semibold text-snow/70 transition-colors hover:text-snow focus-visible:outline-2 focus-visible:outline-offset-2 focus-visible:outline-gold'
const STRIP_OFFSETS = [-2, -1, 0, 1, 2]

export default function ShowcaseSection({ fonts }) {
  const { index, previous, next, goTo } = useCarousel(fonts.length)
  const font = fonts[index]
  const preview = usePreview(font.slug)
  const before = fonts[(index - 1 + fonts.length) % fonts.length]
  const after = fonts[(index + 1) % fonts.length]
  const strip = STRIP_OFFSETS.map((offset) => ({
    offset,
    position: (index + offset + fonts.length) % fonts.length,
  }))

  return (
    <section id="showcase" aria-labelledby="showcase-title" className="scroll-mt-20 bg-ink text-snow dark:border-y dark:border-snow/10 dark:bg-char">
      <div className="mx-auto grid max-w-7xl items-center gap-10 px-5 py-16 sm:px-8 lg:grid-cols-[1fr_1.4fr] lg:gap-20 lg:py-20">
        <div className="min-w-0">
          <h2 id="showcase-title" aria-live="polite" className="sr-only">
            {font.family}
          </h2>
          <div aria-hidden="true" className="flex h-16 items-end text-snow sm:h-20">
            {preview && <PreviewText line={preview.hero} className="h-full! w-auto! max-w-full" />}
          </div>
          <p className="mt-6 max-w-sm leading-relaxed text-snow/75">{font.description}</p>
          <p className="mt-3 text-sm text-snow/45">
            {font.character_count} {SHOWCASE.characters} · {SHOWCASE.meta}
          </p>
          <div className="mt-10 flex max-w-sm items-center justify-between gap-4 border-t border-snow/15 pt-3">
            <button type="button" onClick={previous} aria-label={`${SHOWCASE.previous}: ${before.family}`} className={TEXT_BUTTON}>
              <ArrowIcon left />
              <span className="truncate">{before.family}</span>
            </button>
            <p className="shrink-0 text-xs text-snow/45 tabular-nums">
              {index + 1} {SHOWCASE.of} {fonts.length}
            </p>
            <button type="button" onClick={next} aria-label={`${SHOWCASE.next}: ${after.family}`} className={TEXT_BUTTON}>
              <span className="truncate">{after.family}</span>
              <ArrowIcon />
            </button>
          </div>
        </div>
        <div className="min-w-0">
          <div
            className="rounded-[2rem] px-8 py-14 sm:px-14 sm:py-20 bg-snow text-ink"
          >
            {preview && <PreviewText line={preview.phrase} className="w-full" />}
          </div>
          <div role="group" aria-label={SHOWCASE.strip} className="mt-3 flex gap-2">
            {strip.map(({ offset, position }) => (
              <FilmstripItem
                key={offset}
                font={fonts[position]}
                current={offset === 0}
                onSelect={() => goTo(position)}
                className={Math.abs(offset) === 2 ? 'hidden sm:flex' : ''}
              />
            ))}
          </div>
        </div>
      </div>
    </section>
  )
}
