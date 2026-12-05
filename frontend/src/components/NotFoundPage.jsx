import { PILL_LINK_CLASS } from '../constants/classNames'
import { NOT_FOUND } from '../constants/shop'
import { useFonts } from '../hooks/useFonts'
import SiteFooter from './SiteFooter'
import SiteHeader from './SiteHeader'

export default function NotFoundPage() {
  const { fonts, bundle } = useFonts()

  return (
    <div id="top" className="min-h-dvh bg-white text-ink dark:bg-coal dark:text-snow dark:scheme-dark">
      <SiteHeader bundle={bundle} />
      <main className="mx-auto max-w-3xl px-5 py-24 sm:px-8 lg:py-32">
        <h1 className="text-4xl font-black tracking-tight sm:text-5xl">{NOT_FOUND.title}</h1>
        <p className="mt-4 text-lg leading-relaxed text-ink/80 dark:text-snow/80">{NOT_FOUND.text}</p>
        <ul className="mt-8 flex flex-wrap gap-2">
          <li>
            <a href="/" className={PILL_LINK_CLASS}>
              {NOT_FOUND.home}
            </a>
          </li>
          <li>
            <a href="/#catalog" className={PILL_LINK_CLASS}>
              {NOT_FOUND.browse}
            </a>
          </li>
        </ul>
      </main>
      <SiteFooter fonts={fonts} />
    </div>
  )
}
