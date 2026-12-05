import { useEffect, useState } from 'react'

const REDUCED_MOTION = '(prefers-reduced-motion: reduce)'

export function useRotation(count, delay) {
  const [index, setIndex] = useState(0)
  const [paused, setPaused] = useState(false)

  useEffect(() => {
    if (window.matchMedia(REDUCED_MOTION).matches) setPaused(true)
  }, [])

  useEffect(() => {
    if (paused || count < 2) return undefined
    const timer = setInterval(() => setIndex((current) => (current + 1) % count), delay)
    return () => clearInterval(timer)
  }, [paused, count, delay])

  return { index: count ? index % count : 0, paused, toggle: () => setPaused((current) => !current) }
}
