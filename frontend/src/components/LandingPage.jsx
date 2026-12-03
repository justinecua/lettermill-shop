import { useFonts } from '../hooks/useFonts'
import CatalogBrowser from './CatalogBrowser'
import HeroSection from './HeroSection'
import ShowcaseSection from './ShowcaseSection'
import SiteFooter from './SiteFooter'
import SiteHeader from './SiteHeader'

export default function LandingPage() {
  const { fonts, bundle, error } = useFonts()
  const ready = fonts?.length > 0

  return (
    <div id="top" className="min-h-dvh bg-white text-ink dark:bg-coal dark:text-snow dark:scheme-dark">
      <SiteHeader bundle={bundle} />
      <main>
        <HeroSection fonts={fonts} bundle={bundle} />
        {error && (
          <p role="alert" className="mx-auto max-w-7xl px-5 pb-10 text-sm text-berry sm:px-8">
            {error}
          </p>
        )}
        {ready && (
          <div className="reveal">
            <ShowcaseSection fonts={fonts} />
          </div>
        )}
        {ready && <CatalogBrowser fonts={fonts} bundle={bundle} />}
      </main>
      <SiteFooter fonts={fonts} />
    </div>
  )
}
