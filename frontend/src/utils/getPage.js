import catalog from '../constants/catalog'
import { ALL_CATEGORIES, FONT_CATEGORIES } from '../constants/categories'
import { LEGAL_PAGES } from '../constants/legal'
import { FONTS_PATH } from '../constants/seo'

export function getPage(pathname) {
  const path = pathname.length > 1 ? pathname.replace(/\/+$/, '') : pathname
  if (path === '/' || path === '/index.html') return { name: 'landing' }
  if (path === '/dashboard' || path.startsWith('/dashboard/')) return { name: 'dashboard' }
  const legal = LEGAL_PAGES.find((page) => page.path === path)
  if (legal) return { name: 'legal', key: legal.key }
  if (path.startsWith(`${FONTS_PATH}/`)) {
    const key = path.slice(FONTS_PATH.length + 1)
    if (key !== ALL_CATEGORIES && FONT_CATEGORIES.some((category) => category.key === key)) {
      return { name: 'category', key }
    }
    if (catalog.fonts.some((font) => font.slug === key)) return { name: 'font', key }
  }
  return { name: 'not-found' }
}
