import { useEffect, useState } from 'react'
import { getDashboard } from '../api/catalog/getDashboard'
import { OFFLINE_ERROR } from '../constants/api'

export function useDashboard(onSessionEnded) {
  const [data, setData] = useState(null)
  const [error, setError] = useState('')

  useEffect(() => {
    let active = true

    getDashboard()
      .then((result) => {
        if (!active) return
        if (result.session_ended) onSessionEnded()
        else if (result.error) setError(result.error)
        else setData({ fonts: result.fonts, bundle: result.bundle })
      })
      .catch(() => active && setError(OFFLINE_ERROR))
    return () => {
      active = false
    }
  }, [onSessionEnded])

  const updateBundle = (saved) => setData((current) => current && { ...current, bundle: { ...current.bundle, ...saved } })

  return { fonts: data?.fonts ?? null, bundle: data?.bundle ?? null, error, loading: !data && !error, updateBundle }
}
