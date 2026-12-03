import { LEGAL_CONTACT, LEGAL_PAGES, LEGAL_UPDATED } from '../constants/legal'
import { useDocumentTitle } from '../hooks/useDocumentTitle'
import { useFonts } from '../hooks/useFonts'
import SiteFooter from './SiteFooter'
import SiteHeader from './SiteHeader'

export default function LegalPage({ pageKey }) {
  const { fonts, bundle } = useFonts()
  const page = LEGAL_PAGES.find((item) => item.key === pageKey)
  useDocumentTitle(page.title)

  return (
    <div id="top" className="min-h-dvh bg-white text-ink dark:bg-coal dark:text-snow dark:scheme-dark">
      <SiteHeader bundle={bundle} />
      <main className="mx-auto max-w-3xl px-5 py-16 sm:px-8 lg:py-24">
        <nav aria-label="Legal pages">
          <ul className="flex flex-wrap gap-2">
            {LEGAL_PAGES.map((item) => (
              <li key={item.key}>
                <a
                  href={item.path}
                  aria-current={item.key === page.key ? 'page' : undefined}
                  className="inline-flex min-h-11 items-center rounded-full border border-ink/15 px-5 text-sm font-semibold hover:border-ink focus-visible:outline-2 focus-visible:outline-offset-2 focus-visible:outline-ink aria-[current=page]:border-ink aria-[current=page]:bg-ink aria-[current=page]:text-snow dark:border-snow/20 dark:hover:border-snow dark:focus-visible:outline-snow dark:aria-[current=page]:border-snow dark:aria-[current=page]:bg-snow dark:aria-[current=page]:text-ink"
                >
                  {item.label}
                </a>
              </li>
            ))}
          </ul>
        </nav>
        <h1 className="mt-12 text-4xl font-black tracking-tight sm:text-5xl">{page.title}</h1>
        <p className="mt-3 text-sm text-muted dark:text-snow/60">Last updated {LEGAL_UPDATED}</p>
        <p className="mt-8 text-lg leading-relaxed">{page.intro}</p>
        {page.sections.map((section, sectionIndex) => (
          <section key={section.heading} className="mt-12 border-t border-ink/10 pt-8 dark:border-snow/10">
            <h2 className="flex items-baseline gap-4 text-xl font-black tracking-tight">
              <span className="w-10 shrink-0 text-muted tabular-nums dark:text-snow/50">{sectionIndex + 1}.</span>
              {section.heading}
            </h2>
            {section.paragraphs?.map((paragraph) => (
              <p key={paragraph} className="mt-4 pl-14 leading-relaxed text-ink/80 dark:text-snow/80">
                {paragraph}
              </p>
            ))}
            {section.points && (
              <ol className="mt-4 flex flex-col gap-3">
                {section.points.map((point, pointIndex) => (
                  <li key={point} className="flex items-baseline gap-4 leading-relaxed text-ink/80 dark:text-snow/80">
                    <span className="w-10 shrink-0 text-sm text-muted tabular-nums dark:text-snow/50">
                      {sectionIndex + 1}.{pointIndex + 1}
                    </span>
                    {point}
                  </li>
                ))}
              </ol>
            )}
          </section>
        ))}
        <section className="mt-12 rounded-3xl bg-ink/5 p-6 sm:p-8 dark:bg-snow/5">
          <h2 className="text-xl font-black tracking-tight">Questions</h2>
          <p className="mt-3 leading-relaxed text-ink/80 dark:text-snow/80">
            Email{' '}
            <a
              href={`mailto:${LEGAL_CONTACT}`}
              className="font-semibold underline underline-offset-4 hover:text-muted focus-visible:outline-2 focus-visible:outline-offset-2 focus-visible:outline-ink dark:hover:text-snow/60 dark:focus-visible:outline-snow"
            >
              {LEGAL_CONTACT}
            </a>
            .
          </p>
        </section>
      </main>
      <SiteFooter fonts={fonts} />
    </div>
  )
}
