import { ALL_CATEGORIES, FONT_CATEGORIES } from '../constants/categories'
import { LEGAL_PAGES } from '../constants/legal'
import { FONTS_PATH } from '../constants/seo'
import { FOOTER_LINKS, FOOTER_TEXT, LICENCE_SUMMARY, SITE_NAME, STYLES_TITLE } from '../constants/shop'
import BrandLockup from './BrandLockup'

export default function SiteFooter({ fonts }) {
  const count = fonts?.length ?? 0

  return (
    <footer className="bg-ink text-snow dark:border-t dark:border-snow/10 dark:bg-coal">
      <div className="mx-auto max-w-7xl px-5 pt-16 pb-8 sm:px-8">
        <div className="grid gap-10 sm:grid-cols-2 lg:grid-cols-[2fr_1fr_1fr_1fr]">
          <div className="sm:col-span-2 lg:col-span-1">
            <BrandLockup markClassName="size-10" textClassName="text-3xl" />
            <p className="mt-5 max-w-sm text-base leading-relaxed text-snow/80">{FOOTER_TEXT}</p>
          </div>
          <nav aria-labelledby="footer-shop-title">
            <h2 id="footer-shop-title" className="text-sm text-snow/50">
              Shop
            </h2>
            <ul className="mt-3 flex flex-col">
              {FOOTER_LINKS.map((link) => (
                <li key={link.href}>
                  <a
                    href={link.href}
                    className="inline-flex min-h-11 items-center gap-2 text-sm font-semibold hover:text-gold focus-visible:outline-2 focus-visible:outline-offset-2 focus-visible:outline-gold"
                  >
                    {link.label}
                    {link.count && count > 0 && (
                      <span className="rounded-full bg-snow/10 px-2 py-0.5 text-[11px] font-bold">{count}</span>
                    )}
                  </a>
                </li>
              ))}
            </ul>
          </nav>
          <nav aria-labelledby="footer-styles-title">
            <h2 id="footer-styles-title" className="text-sm text-snow/50">
              {STYLES_TITLE}
            </h2>
            <ul className="mt-3 grid grid-cols-2 gap-x-4 lg:grid-cols-1">
              {FONT_CATEGORIES.filter((category) => category.key !== ALL_CATEGORIES).map((category) => (
                <li key={category.key}>
                  <a
                    href={`${FONTS_PATH}/${category.key}`}
                    className="inline-flex min-h-11 items-center text-sm font-semibold hover:text-gold focus-visible:outline-2 focus-visible:outline-offset-2 focus-visible:outline-gold"
                  >
                    {category.title}
                  </a>
                </li>
              ))}
            </ul>
          </nav>
          <div>
            <h2 className="text-sm text-snow/50">Licence</h2>
            <p className="mt-4 max-w-xs text-sm leading-relaxed text-snow/85">{LICENCE_SUMMARY}</p>
            <a
              href="/licence"
              className="mt-2 inline-flex min-h-11 items-center text-sm font-semibold underline decoration-snow/30 underline-offset-4 hover:decoration-snow focus-visible:outline-2 focus-visible:outline-offset-2 focus-visible:outline-gold"
            >
              Read the full licence
            </a>
          </div>
        </div>
        <div className="mt-14 flex flex-wrap items-center justify-between gap-4 border-t border-snow/10 pt-6 text-xs text-snow/60">
          <p>© 2026 {SITE_NAME}. All rights reserved.</p>
          <nav aria-label="Legal" className="flex flex-wrap items-center gap-x-6 sm:mr-auto sm:ml-8">
            {LEGAL_PAGES.map((page) => (
              <a
                key={page.key}
                href={page.path}
                className="inline-flex min-h-11 items-center hover:text-snow focus-visible:outline-2 focus-visible:outline-offset-2 focus-visible:outline-gold"
              >
                {page.label}
              </a>
            ))}
          </nav>
          <a
            href="#top"
            className="inline-flex min-h-11 items-center hover:text-snow focus-visible:outline-2 focus-visible:outline-offset-2 focus-visible:outline-gold"
          >
            Back to top ↑
          </a>
        </div>
      </div>
    </footer>
  )
}
