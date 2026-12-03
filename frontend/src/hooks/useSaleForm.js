import { useState } from 'react'
import { saveBundle } from '../api/catalog/saveBundle'
import { OFFLINE_ERROR } from '../constants/api'
import { SALE_SAVED } from '../constants/dashboard'
import { validateSale } from '../utils/validateSale'

export function useSaleForm(bundle, onSaved, onSessionEnded) {
  const [values, setValues] = useState({ price_label: bundle.price_label, checkout_url: bundle.checkout_url })
  const [error, setError] = useState('')
  const [notice, setNotice] = useState('')
  const [busy, setBusy] = useState(false)

  const handleChange = ({ target }) => {
    setNotice('')
    setValues((current) => ({ ...current, [target.name]: target.value }))
  }

  const submit = async (event) => {
    event.preventDefault()
    if (busy) return

    const problem = validateSale(values)
    setError(problem ?? '')
    setNotice('')
    if (problem) return

    const body = { price_label: values.price_label.trim(), checkout_url: values.checkout_url.trim() }
    setBusy(true)

    try {
      const result = await saveBundle(body)
      if (result.session_ended) onSessionEnded()
      else if (result.error) setError(result.error)
      else {
        onSaved(result.bundle)
        setNotice(SALE_SAVED)
      }
    } catch {
      setError(OFFLINE_ERROR)
    } finally {
      setBusy(false)
    }
  }

  return { values, error, notice, busy, handleChange, submit }
}
