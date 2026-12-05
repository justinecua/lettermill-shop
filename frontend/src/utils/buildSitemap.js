import { SITE_URL } from '../constants/seo'
import { escapeHtml } from './escapeHtml'

export function buildSitemap(routes) {
  const urls = routes
    .filter((route) => route.listed)
    .map((route) => `  <url><loc>${escapeHtml(`${SITE_URL}${route.path}`)}</loc></url>`)

  return [
    '<?xml version="1.0" encoding="UTF-8"?>',
    '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">',
    ...urls,
    '</urlset>',
    '',
  ].join('\n')
}
