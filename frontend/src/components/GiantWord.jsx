import { PREVIEW_COLOR } from '../constants/fonts'
import { usePreview } from '../hooks/usePreview'
import PreviewText from './PreviewText'

export default function GiantWord({ slug }) {
  const preview = usePreview(slug)

  return (
    <div className={`flex h-full w-full items-center justify-center ${PREVIEW_COLOR}`}>
      {preview?.slug === slug && (
        <PreviewText
          key={slug}
          line={preview.hero}
          className="max-h-full w-full transition-opacity duration-700 starting:opacity-0"
        />
      )}
    </div>
  )
}
