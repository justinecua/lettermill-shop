import { HERO } from '../constants/shop'
import { useRotation } from '../hooks/useRotation'
import ArrowIcon from './ArrowIcon'
import BuyButton from './BuyButton'
import GiantWord from './GiantWord'

export default function HeroSection({ fonts, bundle }) {
  const slugs = HERO.words.filter((slug) => fonts?.some((font) => font.slug === slug))
  const { index, paused, toggle } = useRotation(slugs.length, HERO.delay)
  const slug = slugs[index]

  return (
    <section aria-labelledby="hero-title" className="mx-auto max-w-7xl px-5 pt-8 sm:px-8 lg:pt-12">
      <div aria-hidden="true" className="h-32 sm:h-52 lg:h-64">
        {slug && <GiantWord slug={slug} />}
      </div>
      <div className="mt-10 flex flex-wrap items-center justify-between gap-6 border-t motion-safe:animate-rise border-ink/10 py-10 sm:py-12 dark:border-snow/10">
        <div>
          <h1 id="hero-title" className="text-3xl font-black tracking-tight sm:text-4xl">
            {HERO.title}
          </h1>
        </div>
        <div className="flex flex-wrap items-center gap-3">
          <BuyButton bundle={bundle} />
          <a
            href="#catalog"
            className="inline-flex min-h-11 items-center gap-3 rounded-full border border-ink/20 px-6 text-sm font-semibold hover:border-ink focus-visible:outline-2 focus-visible:outline-offset-2 focus-visible:outline-ink dark:border-snow/25 dark:hover:border-snow dark:focus-visible:outline-snow"
          >
            {HERO.browse} <ArrowIcon />
          </a>
          {slugs.length > 1 && (
            <button
              type="button"
              onClick={toggle}
              aria-pressed={paused}
              aria-label={paused ? HERO.play : HERO.pause}
              className="inline-flex size-11 cursor-pointer items-center justify-center rounded-full border border-ink/20 hover:border-ink focus-visible:outline-2 focus-visible:outline-offset-2 focus-visible:outline-ink dark:border-snow/25 dark:hover:border-snow dark:focus-visible:outline-snow"
            >
              <svg viewBox="0 0 16 16" aria-hidden="true" className="h-4 w-4 fill-current">
                {paused ? <path d="M4 2.5v11l9-5.5z" /> : <path d="M4 2.5h3v11H4zM9 2.5h3v11H9z" />}
              </svg>
            </button>
          )}
        </div>
      </div>
    </section>
  )
}
