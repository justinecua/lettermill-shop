import { FONT_CATEGORIES } from '../constants/categories'
import { CATEGORY_PAGE } from '../constants/shop'
import { useFonts } from '../hooks/useFonts'
import Breadcrumbs from './Breadcrumbs'
import CategoryLinks from './CategoryLinks'
import ProductGrid from './ProductGrid'
import SiteFooter from './SiteFooter'
import SiteHeader from './SiteHeader'

export default function CategoryPage({ category }) {
  const { fonts, bundle } = useFonts()
  const info = FONT_CATEGORIES.find((item) => item.key === category)
  const members = fonts.filter((font) => font.category === category)

  return (
    <div id="top" className="min-h-dvh bg-white text-ink dark:bg-coal dark:text-snow dark:scheme-dark">
      <SiteHeader bundle={bundle} />
      <main className="mx-auto max-w-7xl px-5 pt-4 pb-16 sm:px-8 lg:pb-24">
        <Breadcrumbs items={[{ label: CATEGORY_PAGE.home, href: '/#catalog' }, { label: info.title }]} />
        <h1 className="mt-6 flex items-center gap-3 text-4xl font-black tracking-tight sm:text-5xl">
          {info.title}
          <span className="rounded-full bg-ink px-3 py-1 text-sm font-bold tracking-normal text-snow dark:bg-snow dark:text-ink">
            {members.length}
          </span>
        </h1>
        <p className="mt-4 max-w-2xl text-lg leading-relaxed text-ink/80 dark:text-snow/80">{info.description}</p>
        <div className="mt-8">
          <CategoryLinks label={CATEGORY_PAGE.styles} current={category} />
        </div>
        <ProductGrid fonts={members} bundle={bundle} className="grid-cols-2 sm:grid-cols-3 lg:grid-cols-5" />
      </main>
      <SiteFooter fonts={fonts} />
    </div>
  )
}
