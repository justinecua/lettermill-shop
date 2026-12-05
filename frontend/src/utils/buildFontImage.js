import { SHARE_IMAGE } from '../constants/seo'
import { placePath } from './placePath'

export function buildFontImage({ preview, logo, mark, colors }) {
  const { width, height } = SHARE_IMAGE
  const markLine = { width: mark.size, height: mark.size, d: mark.paths.join(' ') }

  return [
    `<svg xmlns="http://www.w3.org/2000/svg" width="${width}" height="${height}" viewBox="0 0 ${width} ${height}">`,
    `<rect width="${width}" height="${height}" fill="${colors.snow}"/>`,
    placePath(preview.hero, { x: 80, y: 110, width: 1040, height: 280 }, colors.ink),
    `<rect x="80" y="490" width="1040" height="2" fill="${colors.ink}" fill-opacity="0.12"/>`,
    placePath(markLine, { x: 80, y: 528, width: 48, height: 48 }, colors.berry, 'left'),
    placePath(logo, { x: 148, y: 534, width: 360, height: 36 }, colors.ink, 'left'),
    '</svg>',
  ].join('')
}
