import { useState } from 'react'

export function useCarousel(count) {
  const [index, setIndex] = useState(0)
  const safeIndex = count ? index % count : 0

  const previous = () => setIndex(count ? (safeIndex - 1 + count) % count : 0)
  const next = () => setIndex(count ? (safeIndex + 1) % count : 0)
  const goTo = (target) => setIndex(count ? ((target % count) + count) % count : 0)

  return { index: safeIndex, previous, next, goTo }
}
