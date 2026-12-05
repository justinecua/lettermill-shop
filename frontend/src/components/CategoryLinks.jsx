import { ALL_CATEGORIES, FONT_CATEGORIES } from '../constants/categories'
import { PILL_LINK_CLASS } from '../constants/classNames'
import { FONTS_PATH } from '../constants/seo'

export default function CategoryLinks({ label, current }) {
  return (
    <nav aria-label={label}>
      <ul className="flex flex-wrap gap-2">
        {FONT_CATEGORIES.filter((category) => category.key !== ALL_CATEGORIES).map((category) => (
          <li key={category.key}>
            <a
              href={`${FONTS_PATH}/${category.key}`}
              aria-current={category.key === current ? 'page' : undefined}
              className={PILL_LINK_CLASS}
            >
              {category.label}
            </a>
          </li>
        ))}
      </ul>
    </nav>
  )
}
