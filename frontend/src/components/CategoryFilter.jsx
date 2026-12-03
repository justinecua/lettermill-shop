import { FONT_CATEGORIES } from '../constants/categories'
import { countByCategory } from '../utils/countByCategory'

export default function CategoryFilter({ fonts, active, onChoose }) {
  const counts = countByCategory(fonts)

  return (
    <div className="relative w-full sm:w-56">
      <select
        aria-label="Filter by category"
        value={active}
        onChange={(event) => onChoose(event.target.value)}
        className="min-h-12 w-full cursor-pointer appearance-none rounded-full border border-ink/15 bg-white pr-11 pl-5 text-base font-semibold shadow-sm transition-colors hover:border-ink/30 focus-visible:border-ink focus-visible:outline-2 focus-visible:outline-offset-2 focus-visible:outline-ink dark:border-snow/15 dark:bg-char dark:hover:border-snow/30 dark:focus-visible:border-snow dark:focus-visible:outline-snow"
      >
        {FONT_CATEGORIES.filter((category) => counts[category.key]).map((category) => (
          <option key={category.key} value={category.key}>
            {category.label} ({counts[category.key]})
          </option>
        ))}
      </select>
      <svg
        viewBox="0 0 16 16"
        aria-hidden="true"
        className="pointer-events-none absolute top-1/2 right-4 h-4 w-4 -translate-y-1/2 fill-none stroke-current stroke-[1.5]"
      >
        <path d="M4 6l4 4 4-4" />
      </svg>
    </div>
  )
}
