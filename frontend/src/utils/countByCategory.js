import { ALL_CATEGORIES } from '../constants/categories'

export function countByCategory(fonts) {
  const counts = { [ALL_CATEGORIES]: fonts.length }
  fonts.forEach((font) => {
    counts[font.category] = (counts[font.category] ?? 0) + 1
  })
  return counts
}
