import { NAV_LINKS, SITE_NAME } from '../constants/shop'
import BrandLockup from './BrandLockup'
import BuyButton from './BuyButton'
import ThemeToggle from './ThemeToggle'

export default function SiteHeader({ bundle }) {
  return (
    <header className="scroll-shade sticky top-0 z-20 border-b border-white/60 bg-white/55 backdrop-blur-xl backdrop-saturate-150 dark:border-snow/10 dark:bg-coal/50">
      <div className="mx-auto flex max-w-7xl items-center justify-between gap-6 px-5 py-3 sm:px-8">
        <a
          href="/"
          aria-label={`${SITE_NAME} home`}
          className="flex min-h-11 items-center gap-3 focus-visible:outline-2 focus-visible:outline-offset-4 focus-visible:outline-ink dark:focus-visible:outline-snow"
        >
          <BrandLockup textClassName="hidden text-2xl sm:inline" />
        </a>
        <nav aria-label="Main" className="hidden lg:block">
          <ul className="flex gap-8">
            {NAV_LINKS.map((link) => (
              <li key={link.href}>
                <a
                  href={link.href}
                  className="inline-flex min-h-11 items-center text-sm font-medium hover:text-muted focus-visible:outline-2 focus-visible:outline-ink dark:hover:text-snow/60 dark:focus-visible:outline-snow"
                >
                  {link.label}
                </a>
              </li>
            ))}
          </ul>
        </nav>
        <div className="flex items-center gap-3">
          <ThemeToggle />
          <BuyButton bundle={bundle} compact />
        </div>
      </div>
    </header>
  )
}
