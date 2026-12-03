import { FILE_BUTTON_CLASS } from '../constants/classNames'
import { FILE_KINDS } from '../constants/fonts'
import { formatBytes } from '../utils/formatBytes'

export default function FileButtons({ font, downloading, onDownloadFont }) {
  return (
    <div className="flex flex-wrap gap-3 p-6">
      {FILE_KINDS.map((kind) => {
        const file = font.files[kind]
        const busy = downloading === `${font.slug}:${kind}`
        return (
          <button
            key={kind}
            type="button"
            onClick={() => onDownloadFont(font.slug, kind)}
            aria-disabled={busy || file.size == null}
            aria-label={`Download ${font.family} ${kind.toUpperCase()}`}
            className={FILE_BUTTON_CLASS}
          >
            {busy ? 'Downloading…' : `${kind.toUpperCase()} · ${formatBytes(file.size)}`}
          </button>
        )
      })}
    </div>
  )
}
