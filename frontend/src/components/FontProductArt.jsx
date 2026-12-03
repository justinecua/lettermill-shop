import { PREVIEW_COLOR } from '../constants/fonts'
import { usePreview } from '../hooks/usePreview'
import PreviewText from './PreviewText'

export default function FontProductArt({ slug }) {
  const preview = usePreview(slug)

  return (
    <div className={`grid w-full min-w-0 place-items-center ${PREVIEW_COLOR}`}>
      {preview && (
        <>
          <PreviewText
            line={preview.hero}
            className="col-start-1 row-start-1 w-full transition-opacity duration-300 group-hover:opacity-0 group-focus-visible:opacity-0"
          />
          <PreviewText
            line={preview.phrase}
            className="col-start-1 row-start-1 w-full opacity-0 transition-opacity duration-300 group-hover:opacity-100 group-focus-visible:opacity-100"
          />
        </>
      )}
    </div>
  )
}
