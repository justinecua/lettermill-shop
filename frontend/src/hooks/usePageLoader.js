import { useEffect, useState } from 'react'

const SHORTEST_SHOW = 700
const FADE_TIME = 300

export function usePageLoader() {
  const [phase, setPhase] = useState('shown')

  useEffect(() => {
    const timers = []
    const leave = () => {
      const wait = Math.max(0, SHORTEST_SHOW - performance.now())
      timers.push(setTimeout(() => setPhase('leaving'), wait))
      timers.push(setTimeout(() => setPhase('gone'), wait + FADE_TIME))
    }

    if (document.readyState === 'complete') leave()
    else window.addEventListener('load', leave, { once: true })
    return () => {
      window.removeEventListener('load', leave)
      timers.forEach(clearTimeout)
    }
  }, [])

  return phase
}
