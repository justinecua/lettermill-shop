import { SHARE_IMAGE } from '../constants/seo'
import { placePath } from './placePath'

const COLUMNS = 3

export function buildHomeImage({ heroes, logo, mark, colors }) {
  const { width, height } = SHARE_IMAGE
  const markLine = { width: mark.size, height: mark.size, d: mark.paths.join(' ') }
  const cells = heroes.map((hero, index) =>
    placePath(
      hero,
      { x: 80 + (index % COLUMNS) * 360, y: 250 + Math.floor(index / COLUMNS) * 160, width: 320, height: 110 },
      colors.ink,
    ),
  )

  return [
    `<svg xmlns="http://www.w3.org/2000/svg" width="${width}" height="${height}" viewBox="0 0 ${width} ${height}">`,
    `<rect width="${width}" height="${height}" fill="${colors.snow}"/>`,
    placePath(markLine, { x: 80, y: 70, width: 96, height: 96 }, colors.berry, 'left'),
    placePath(logo, { x: 204, y: 82, width: 760, height: 72 }, colors.ink, 'left'),
    `<rect x="80" y="210" width="1040" height="2" fill="${colors.ink}" fill-opacity="0.12"/>`,
    ...cells,
    '</svg>',
  ].join('')
}
