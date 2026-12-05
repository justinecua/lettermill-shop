import { useEffect, useState } from 'react'
import { getPage } from '../utils/getPage'

export function useRoute(path) {
  const [page, setPage] = useState(() => getPage(path))

  useEffect(() => {
    const handlePopState = () => setPage(getPage(window.location.pathname))

    window.addEventListener('popstate', handlePopState)
    return () => window.removeEventListener('popstate', handlePopState)
  }, [])

  return { page }
}
