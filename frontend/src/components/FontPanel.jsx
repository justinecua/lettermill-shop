import { CARD_CLASS } from '../constants/classNames'
import { FONT_CLASSES } from '../constants/fonts'
import { FONT_LOAD_FAILED } from '../constants/dashboard'
import FileButtons from './FileButtons'
import GlyphGrid from './GlyphGrid'

export default function FontPanel({ font, ready, text, size, downloading, onDownloadFont }) {
  return (
    <article className={`overflow-hidden ${CARD_CLASS}`}>
      <div className="flex flex-wrap items-start justify-between gap-4 border-b border-ink/5 p-6">
        <div>
          <h2 className="text-xl font-black">{font.family}</h2>
          <p className="mt-1 max-w-xl text-muted">{font.description}</p>
        </div>
        <dl className="flex gap-6 text-sm">
          <div>
            <dt className="text-muted">Glyphs</dt>
            <dd className="font-bold">{font.glyph_count}</dd>
          </div>
          <div>
            <dt className="text-muted">Characters</dt>
            <dd className="font-bold">{font.character_count}</dd>
          </div>
        </dl>
      </div>
      <div className="bg-snow px-6 py-8">
        {ready === false ? (
          <p role="alert" className="text-berry">
            {FONT_LOAD_FAILED}
          </p>
        ) : (
          <p
            className={`leading-tight break-words text-ink transition-opacity ${FONT_CLASSES[font.slug]} ${size.className} ${ready ? 'opacity-100' : 'opacity-0'}`}
          >
            {text || 'Type something above'}
          </p>
        )}
      </div>
      <GlyphGrid font={font} />
      <FileButtons font={font} downloading={downloading} onDownloadFont={onDownloadFont} />
    </article>
  )
}
