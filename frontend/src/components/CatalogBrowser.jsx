import { CATALOG } from '../constants/shop'
import { useCatalog } from '../hooks/useCatalog'
import CategoryFilter from './CategoryFilter'
import ProductGrid from './ProductGrid'
import SearchIcon from './SearchIcon'

export default function CatalogBrowser({ fonts, bundle }) {
  const catalog = useCatalog(fonts)
  const remaining = catalog.total - catalog.shown.length

  return (
    <section id="catalog" aria-labelledby="catalog-title" className="scroll-mt-20 bg-ink/[0.03] dark:bg-snow/[0.03]">
      <div className="mx-auto max-w-7xl px-5 py-16 sm:px-8 lg:py-20">
        <div className="grid gap-8 lg:grid-cols-[1fr_auto] lg:items-end">
          <div>
            <h2 id="catalog-title" className="flex items-center gap-3 text-4xl font-black tracking-tight sm:text-5xl">
              {CATALOG.title}
              <span className="rounded-full bg-ink px-3 py-1 text-sm font-bold tracking-normal text-snow dark:bg-snow dark:text-ink">
                {fonts.length}
              </span>
            </h2>
          </div>
          <div className="flex w-full flex-col gap-3 sm:flex-row lg:w-auto">
            <CategoryFilter fonts={fonts} active={catalog.category} onChoose={catalog.chooseCategory} />
            <div role="search" className="relative w-full lg:w-80">
              <SearchIcon className="pointer-events-none absolute top-1/2 left-4 -translate-y-1/2 text-muted dark:text-snow/50" />
              <input
                type="search"
                aria-label={CATALOG.search}
                value={catalog.query}
                onChange={catalog.handleQuery}
                placeholder={CATALOG.placeholder}
                className="min-h-12 w-full rounded-full border border-ink/15 bg-white pr-4 pl-11 text-base shadow-sm transition-colors placeholder:text-muted/70 hover:border-ink/30 focus-visible:border-ink focus-visible:outline-2 focus-visible:outline-offset-2 focus-visible:outline-ink dark:border-snow/15 dark:bg-char dark:placeholder:text-snow/40 dark:hover:border-snow/30 dark:focus-visible:border-snow dark:focus-visible:outline-snow"
              />
            </div>
          </div>
        </div>
        <div className="mt-10 flex items-center gap-4 border-t border-ink/10 pt-4 dark:border-snow/10">
          <p role="status" className="text-xs font-semibold tracking-wide text-muted uppercase dark:text-snow/50">
            {catalog.total === 0 ? CATALOG.empty : `Showing ${catalog.shown.length} of ${catalog.total}`}
          </p>
        </div>
        <div key={catalog.category} className="motion-safe:animate-fade-in">
          <ProductGrid fonts={catalog.shown} bundle={bundle} className="grid-cols-2 sm:grid-cols-3 lg:grid-cols-5" />
        </div>
        {catalog.hasMore && (
          <div className="mt-12 flex justify-center">
            <button
              type="button"
              onClick={catalog.showMore}
              className="inline-flex min-h-11 cursor-pointer items-center gap-2 rounded-full bg-ink px-6 text-sm font-semibold text-snow transition-colors hover:bg-ink/85 focus-visible:outline-2 focus-visible:outline-offset-2 focus-visible:outline-ink dark:bg-snow dark:text-ink dark:hover:bg-snow/85 dark:focus-visible:outline-snow"
            >
              {CATALOG.more}
              <span className="text-snow/60 dark:text-ink/50">· {remaining} left</span>
            </button>
          </div>
        )}
      </div>
    </section>
  )
}
