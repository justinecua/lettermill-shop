import { useEffect, useState } from 'react'
import { REQUEST_TIMEOUT } from '../constants/api'

export function useMark() {
  const [mark, setMark] = useState(null)

  useEffect(() => {
    let active = true

    fetch('/previews/mark.json', { signal: AbortSignal.timeout(REQUEST_TIMEOUT) })
      .then((response) => (response.ok ? response.json() : null))
      .then((result) => active && setMark(result))
      .catch(() => active && setMark(null))
    return () => {
      active = false
    }
  }, [])

  return mark
}
