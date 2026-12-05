import { SHARE_IMAGE } from '../constants/seo'
import { SITE_NAME } from '../constants/shop'
import { escapeHtml } from './escapeHtml'

export function renderHead(meta) {
  const property = (name, content) => `<meta property="${name}" content="${escapeHtml(content)}" />`
  const named = (name, content) => `<meta name="${name}" content="${escapeHtml(content)}" />`

  return [
    `<title>${escapeHtml(meta.title)}</title>`,
    named('description', meta.description),
    meta.noindex ? named('robots', 'noindex') : `<link rel="canonical" href="${escapeHtml(meta.url)}" />`,
    property('og:type', 'website'),
    property('og:site_name', SITE_NAME),
    property('og:title', meta.title),
    property('og:description', meta.description),
    property('og:url', meta.url),
    property('og:image', meta.image),
    property('og:image:width', SHARE_IMAGE.width),
    property('og:image:height', SHARE_IMAGE.height),
    property('og:image:alt', meta.imageAlt),
    named('twitter:card', 'summary_large_image'),
    named('twitter:title', meta.title),
    named('twitter:description', meta.description),
    named('twitter:image', meta.image),
    ...meta.schema.map(
      (item) => `<script type="application/ld+json">${JSON.stringify(item).replace(/</g, '\\u003c')}</script>`,
    ),
  ].join('\n    ')
}
