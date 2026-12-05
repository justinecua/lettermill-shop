import { FONT_CATEGORIES } from '../constants/categories'
import { TEXT_LINK_CLASS } from '../constants/classNames'
import { FONTS_PATH } from '../constants/seo'
import { FONT_PAGE } from '../constants/shop'
import { useFonts } from '../hooks/useFonts'
import Breadcrumbs from './Breadcrumbs'
import BuyButton from './BuyButton'
import FontSpecimen from './FontSpecimen'
import NotFoundPage from './NotFoundPage'
import ProductGrid from './ProductGrid'
import SiteFooter from './SiteFooter'
import SiteHeader from './SiteHeader'

const RELATED_LIMIT = 10

export default function FontPage({ slug }) {
  const { fonts, bundle } = useFonts()
  const font = fonts.find((item) => item.slug === slug)

  if (!font) return <NotFoundPage />

  const category = FONT_CATEGORIES.find((item) => item.key === font.category)
  const related = fonts
    .filter((item) => item.category === font.category && item.slug !== font.slug)
    .slice(0, RELATED_LIMIT)

  return (
    <div id="top" className="min-h-dvh bg-white text-ink dark:bg-coal dark:text-snow dark:scheme-dark">
      <SiteHeader bundle={bundle} />
      <main className="mx-auto max-w-7xl px-5 pt-4 pb-16 sm:px-8 lg:pb-24">
        <Breadcrumbs
          items={[
            { label: FONT_PAGE.home, href: '/#catalog' },
            { label: category.title, href: `${FONTS_PATH}/${category.key}` },
            { label: font.family },
          ]}
        />
        <div className="mt-6 flex flex-wrap items-end justify-between gap-6">
          <div className="max-w-2xl">
            <h1 className="text-4xl font-black tracking-tight sm:text-5xl">
              {font.family} {FONT_PAGE.suffix}
            </h1>
            <p className="mt-4 text-lg leading-relaxed text-ink/80 dark:text-snow/80">{font.description}</p>
            <p className="mt-3 text-sm text-muted dark:text-snow/60">
              {font.character_count} {FONT_PAGE.characters} · {FONT_PAGE.formats}
            </p>
          </div>
          <BuyButton bundle={bundle} />
        </div>
        <div className="mt-10">
          <FontSpecimen slug={font.slug} />
        </div>
        <p className="mt-10 max-w-2xl leading-relaxed text-ink/80 dark:text-snow/80">
          {font.family} {FONT_PAGE.bundleStart} {fonts.length} {FONT_PAGE.bundleEnd}{' '}
          <a href="/licence" className={TEXT_LINK_CLASS}>
            {FONT_PAGE.licence}
          </a>
          .
        </p>
        {related.length > 0 && (
          <section aria-labelledby="related-title" className="mt-16 border-t border-ink/10 pt-10 dark:border-snow/10">
            <h2 id="related-title" className="text-2xl font-black tracking-tight sm:text-3xl">
              {FONT_PAGE.related} {category.label.toLowerCase()} {FONT_PAGE.relatedSuffix}
            </h2>
            <ProductGrid fonts={related} bundle={bundle} className="grid-cols-2 sm:grid-cols-3 lg:grid-cols-5" />
          </section>
        )}
      </main>
      <SiteFooter fonts={fonts} />
    </div>
  )
}
