import { useState } from 'react'
import { login } from '../api/account/login'
import { OFFLINE_ERROR } from '../constants/api'
import { validateLogin } from '../utils/validateLogin'

export function useLoginForm(onSignedIn) {
  const [values, setValues] = useState({ username: '', password: '' })
  const [error, setError] = useState('')
  const [busy, setBusy] = useState(false)

  const handleChange = ({ target }) => setValues((current) => ({ ...current, [target.name]: target.value }))

  const submit = async (event) => {
    event.preventDefault()
    if (busy) return

    const problem = validateLogin(values)
    setError(problem ?? '')
    if (problem) return

    const body = { username: values.username.trim(), password: values.password }
    setBusy(true)

    try {
      const result = await login(body)
      if (result.error) setError(result.error)
      else onSignedIn(result)
    } catch {
      setError(OFFLINE_ERROR)
    } finally {
      setBusy(false)
    }
  }

  return { values, error, busy, handleChange, submit }
}
