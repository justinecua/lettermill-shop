import { StrictMode } from 'react'
import { renderToString } from 'react-dom/server'
import App from './App'
import catalog from './constants/catalog'
import mark from './constants/mark.json'
import { HERO } from './constants/shop'
import { SHARE_IMAGE, ROBOTS_TXT } from './constants/seo'
import { buildFontImage } from './utils/buildFontImage'
import { buildHomeImage } from './utils/buildHomeImage'
import { buildSitemap } from './utils/buildSitemap'
import { getPage } from './utils/getPage'
import { getPageMeta } from './utils/getPageMeta'
import { listRoutes } from './utils/listRoutes'
import { renderHead } from './utils/renderHead'

const HOME_IMAGE_WORDS = 6

export function renderSite({ template, previews, logo, colors }) {
  const { fonts } = catalog
  const routes = listRoutes(fonts)
  const pages = routes.map((route) => {
    const body =
      getPage(route.path).name === 'dashboard'
        ? ''
        : renderToString(
            <StrictMode>
              <App path={route.path} />
            </StrictMode>,
          )
    return {
      file: route.file,
      text: template
        .replace('<title>Lettermill</title>', renderHead(getPageMeta(route.path, fonts)))
        .replace('<div id="root"></div>', `<div id="root">${body}</div>`),
    }
  })
  const heroes = HERO.words.slice(0, HOME_IMAGE_WORDS).map((slug) => previews[slug].hero)
  const images = [
    { file: `${SHARE_IMAGE.folder.slice(1)}/${SHARE_IMAGE.home}.png`, svg: buildHomeImage({ heroes, logo, mark, colors }) },
    ...fonts.map((font) => ({
      file: `${SHARE_IMAGE.folder.slice(1)}/${font.slug}.png`,
      svg: buildFontImage({ preview: previews[font.slug], logo, mark, colors }),
    })),
  ]

  return [
    ...pages,
    { file: 'sitemap.xml', text: buildSitemap(routes) },
    { file: 'robots.txt', text: ROBOTS_TXT },
    ...images,
  ]
}
