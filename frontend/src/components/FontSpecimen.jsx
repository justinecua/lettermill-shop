import { PREVIEW_COLOR } from '../constants/fonts'
import { FONT_PAGE } from '../constants/shop'
import { usePreview } from '../hooks/usePreview'
import MillLoader from './MillLoader'
import PreviewText from './PreviewText'

export default function FontSpecimen({ slug }) {
  const preview = usePreview(slug)

  if (!preview) {
    return (
      <div className="grid min-h-96 place-items-center rounded-3xl bg-ink/5 dark:bg-snow/5">
        <MillLoader label={FONT_PAGE.loading} className={PREVIEW_COLOR} />
      </div>
    )
  }

  return (
    <div className={`flex flex-col gap-4 ${PREVIEW_COLOR}`}>
      <div className="grid place-items-center rounded-3xl bg-ink/5 px-6 py-16 sm:px-16 sm:py-24 dark:bg-snow/5">
        <PreviewText line={preview.hero} className="w-full" />
      </div>
      <div className="grid gap-4 lg:grid-cols-2">
        <div className="grid place-items-center rounded-3xl bg-ink/5 px-6 py-12 sm:px-12 dark:bg-snow/5">
          <PreviewText line={preview.phrase} className="w-full" />
        </div>
        <ul className="flex flex-col justify-center gap-6 rounded-3xl bg-ink/5 px-6 py-12 sm:px-12 dark:bg-snow/5">
          {preview.lines.map((line) => (
            <li key={line.text}>
              <PreviewText line={line} className="h-8! w-auto! sm:h-10!" />
            </li>
          ))}
        </ul>
      </div>
    </div>
  )
}
