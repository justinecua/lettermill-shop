import { FONT_CATEGORIES } from '../constants/categories'
import { LEGAL_PAGES } from '../constants/legal'
import {
  BUNDLE_OFFER,
  DASHBOARD_TITLE,
  FONTS_PATH,
  HOME_META,
  NOT_FOUND_TITLE,
  SHARE_IMAGE,
  SITE_URL,
} from '../constants/seo'
import { SITE_NAME } from '../constants/shop'
import { getPage } from './getPage'

const MAX_DESCRIPTION = 160

export function getPageMeta(path, fonts) {
  const page = getPage(path)
  const url = `${SITE_URL}${path}`
  const imageFor = (name) => `${SITE_URL}${SHARE_IMAGE.folder}/${name}.png`
  const named = (title) => `${title} · ${SITE_NAME}`
  const shorten = (text) =>
    text.length > MAX_DESCRIPTION ? `${text.slice(0, MAX_DESCRIPTION - 1).replace(/\s+\S*$/, '')}…` : text
  const brand = { '@type': 'Brand', name: SITE_NAME }
  const offer = (offerUrl) => ({
    '@type': 'Offer',
    price: BUNDLE_OFFER.price,
    priceCurrency: BUNDLE_OFFER.currency,
    availability: 'https://schema.org/InStock',
    url: offerUrl,
  })
  const breadcrumbs = (items) => ({
    '@context': 'https://schema.org',
    '@type': 'BreadcrumbList',
    itemListElement: items.map((item, index) => ({
      '@type': 'ListItem',
      position: index + 1,
      name: item.name,
      item: item.url,
    })),
  })
  const home = { name: SITE_NAME, url: `${SITE_URL}/` }

  if (page.name === 'landing') {
    const image = imageFor(SHARE_IMAGE.home)
    return {
      ...HOME_META,
      url: home.url,
      image,
      imageAlt: `${SITE_NAME}: ${fonts.length} original display fonts`,
      schema: [
        { '@context': 'https://schema.org', '@type': 'WebSite', name: SITE_NAME, url: home.url },
        {
          '@context': 'https://schema.org',
          '@type': 'Product',
          name: BUNDLE_OFFER.name,
          description: HOME_META.description,
          image,
          brand,
          offers: offer(home.url),
        },
      ],
    }
  }

  if (page.name === 'font') {
    const font = fonts.find((item) => item.slug === page.key)
    const category = FONT_CATEGORIES.find((item) => item.key === font.category)
    const image = imageFor(font.slug)
    const description = shorten(
      `${font.description} Get it with ${fonts.length - 1} more fonts for ${BUNDLE_OFFER.label}.`,
    )
    return {
      title: named(`${font.family} Font – ${category.label} Display Font`),
      description,
      url,
      image,
      imageAlt: `${font.family} font preview`,
      schema: [
        {
          '@context': 'https://schema.org',
          '@type': 'Product',
          name: `${font.family} font`,
          description,
          image,
          brand,
          category: 'Fonts',
          offers: offer(url),
        },
        breadcrumbs([
          home,
          { name: category.title, url: `${SITE_URL}${FONTS_PATH}/${category.key}` },
          { name: font.family, url },
        ]),
      ],
    }
  }

  if (page.name === 'category') {
    const category = FONT_CATEGORIES.find((item) => item.key === page.key)
    const members = fonts.filter((font) => font.category === category.key)
    const title = `${category.title.charAt(0).toUpperCase()}${category.title.slice(1)}`
    return {
      title: named(`${title} – ${members.length} Original Display Fonts`),
      description: shorten(category.description),
      url,
      image: imageFor(SHARE_IMAGE.home),
      imageAlt: `${title} from ${SITE_NAME}`,
      schema: [
        {
          '@context': 'https://schema.org',
          '@type': 'CollectionPage',
          name: title,
          description: category.description,
          url,
          mainEntity: {
            '@type': 'ItemList',
            itemListElement: members.map((font, index) => ({
              '@type': 'ListItem',
              position: index + 1,
              url: `${SITE_URL}${FONTS_PATH}/${font.slug}`,
              name: font.family,
            })),
          },
        },
        breadcrumbs([home, { name: title, url }]),
      ],
    }
  }

  if (page.name === 'legal') {
    const legal = LEGAL_PAGES.find((item) => item.key === page.key)
    return {
      title: named(legal.title),
      description: shorten(legal.intro),
      url,
      image: imageFor(SHARE_IMAGE.home),
      imageAlt: SITE_NAME,
      schema: [],
    }
  }

  return {
    title: named(page.name === 'dashboard' ? DASHBOARD_TITLE : NOT_FOUND_TITLE),
    description: HOME_META.description,
    url,
    image: imageFor(SHARE_IMAGE.home),
    imageAlt: SITE_NAME,
    noindex: true,
    schema: [],
  }
}
