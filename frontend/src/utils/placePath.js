export function placePath(line, box, color, align = 'center') {
  const scale = Math.min(box.width / line.width, box.height / line.height)
  const x = align === 'left' ? box.x : box.x + (box.width - line.width * scale) / 2
  const y = box.y + (box.height - line.height * scale) / 2
  const round = (value) => Math.round(value * 1000) / 1000

  return `<path transform="translate(${round(x)} ${round(y)}) scale(${round(scale)})" d="${line.d}" fill="${color}"/>`
}
