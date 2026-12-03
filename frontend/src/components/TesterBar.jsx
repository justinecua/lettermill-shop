import { FIELD_CLASS } from '../constants/classNames'
import { TESTER_SIZES } from '../constants/tester'

export default function TesterBar({ text, size, sizeIndex, onText, onSize }) {
  return (
    <section
      aria-label="Font tester"
      className="sticky top-0 z-10 flex flex-wrap items-end gap-4 rounded-3xl bg-white/90 p-5 shadow-sm ring-1 ring-ink/5 backdrop-blur"
    >
      <label className="flex min-w-60 flex-1 flex-col text-sm font-semibold">
        Test text
        <input value={text} onChange={onText} maxLength={120} className={FIELD_CLASS} />
      </label>
      <label className="flex w-56 flex-col gap-2 text-sm font-semibold">
        Size: {size.px}px
        <input
          type="range"
          min="0"
          max={TESTER_SIZES.length - 1}
          value={sizeIndex}
          onChange={onSize}
          className="accent-berry"
        />
      </label>
    </section>
  )
}
