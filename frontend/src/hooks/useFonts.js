import { useEffect, useState } from 'react'
import { getFonts } from '../api/catalog/getFonts'
import { OFFLINE_ERROR } from '../constants/api'
import catalog from '../constants/catalog'

export function useFonts() {
  const [state, setState] = useState({ fonts: catalog.fonts, bundle: null, error: '' })

  useEffect(() => {
    let active = true

    getFonts()
      .then(
        (result) =>
          active &&
          setState((current) =>
            result.error
              ? { fonts: current.fonts, bundle: null, error: result.error }
              : { fonts: result.fonts, bundle: result.bundle, error: '' },
          ),
      )
      .catch(() => active && setState((current) => ({ fonts: current.fonts, bundle: null, error: OFFLINE_ERROR })))
    return () => {
      active = false
    }
  }, [])

  return state
}
