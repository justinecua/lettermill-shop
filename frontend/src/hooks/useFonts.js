import { useEffect, useState } from 'react'
import { getFonts } from '../api/catalog/getFonts'
import { OFFLINE_ERROR } from '../constants/api'

export function useFonts() {
  const [state, setState] = useState({ fonts: null, bundle: null, error: '' })

  useEffect(() => {
    let active = true

    getFonts()
      .then(
        (result) =>
          active &&
          setState(
            result.error
              ? { fonts: null, bundle: null, error: result.error }
              : { fonts: result.fonts, bundle: result.bundle, error: '' },
          ),
      )
      .catch(() => active && setState({ fonts: null, bundle: null, error: OFFLINE_ERROR }))
    return () => {
      active = false
    }
  }, [])

  return state
}
