import { useState } from 'react'
import { getBundleFile } from '../api/catalog/getBundleFile'
import { getFontFile } from '../api/catalog/getFontFile'
import { OFFLINE_ERROR } from '../constants/api'

export function useDownload(onSessionEnded) {
  const [downloading, setDownloading] = useState('')
  const [error, setError] = useState('')

  const save = async (key, request) => {
    if (downloading) return
    setDownloading(key)
    setError('')

    try {
      const result = await request()
      if (result.session_ended) onSessionEnded()
      else if (result.error) setError(result.error)
      else {
        const url = URL.createObjectURL(result.blob)
        const link = document.createElement('a')
        link.href = url
        link.download = result.name
        link.click()
        setTimeout(() => URL.revokeObjectURL(url), 1000)
      }
    } catch {
      setError(OFFLINE_ERROR)
    } finally {
      setDownloading('')
    }
  }

  return {
    downloading,
    error,
    downloadFont: (slug, kind) => save(`${slug}:${kind}`, () => getFontFile(slug, kind)),
    downloadBundle: () => save('bundle', getBundleFile),
  }
}
