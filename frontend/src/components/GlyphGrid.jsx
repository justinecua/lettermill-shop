import { FONT_CLASSES, GLYPH_SET } from '../constants/fonts'

export default function GlyphGrid({ font }) {
  return (
    <ul aria-label={`${font.family} characters`} className="grid grid-cols-6 gap-px bg-ink/5 sm:grid-cols-9 lg:grid-cols-13">
      {[...GLYPH_SET].map((character) => (
        <li key={character} className="flex aspect-square items-center justify-center bg-white">
          <span className={`text-4xl text-ink ${FONT_CLASSES[font.slug]}`}>{character}</span>
        </li>
      ))}
    </ul>
  )
}
