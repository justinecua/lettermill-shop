import { ALL_CATEGORIES } from '../constants/categories'

export function filterFonts(fonts, query, category = ALL_CATEGORIES) {
  const words = query.trim().toLowerCase().split(/\s+/).filter(Boolean)

  return fonts.filter((font) => {
    if (category !== ALL_CATEGORIES && font.category !== category) return false
    const text = `${font.family} ${font.description ?? ''} ${font.category ?? ''}`.toLowerCase()
    return words.every((word) => text.includes(word))
  })
}
