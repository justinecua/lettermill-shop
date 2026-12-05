import { ALL_CATEGORIES, FONT_CATEGORIES } from '../constants/categories'
import { LEGAL_PAGES } from '../constants/legal'
import { FONTS_PATH } from '../constants/seo'

export function listRoutes(fonts) {
  const listed = [
    '/',
    ...FONT_CATEGORIES.filter((category) => category.key !== ALL_CATEGORIES).map(
      (category) => `${FONTS_PATH}/${category.key}`,
    ),
    ...fonts.map((font) => `${FONTS_PATH}/${font.slug}`),
    ...LEGAL_PAGES.map((page) => page.path),
  ]

  return [
    ...listed.map((path) => ({
      path,
      file: path === '/' ? 'index.html' : `${path.slice(1)}/index.html`,
      listed: true,
    })),
    { path: '/404', file: '404.html', listed: false },
    { path: '/dashboard', file: 'dashboard/index.html', listed: false },
  ]
}
