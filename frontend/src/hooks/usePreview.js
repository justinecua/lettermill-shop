import { useEffect, useState } from 'react'
import { getPreview } from '../api/previews/getPreview'

export function usePreview(slug) {
  const [preview, setPreview] = useState(null)

  useEffect(() => {
    let active = true

    getPreview(slug)
      .then((result) => active && setPreview(result))
      .catch(() => active && setPreview(null))
    return () => {
      active = false
    }
  }, [slug])

  return preview
}
