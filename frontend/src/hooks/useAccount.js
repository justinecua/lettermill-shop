import { useCallback, useEffect, useState } from 'react'
import { getMyAccount } from '../api/account/getMyAccount'
import { logout } from '../api/account/logout'
import { clearSession } from '../api/session/clearSession'
import { readSession } from '../api/session/readSession'
import { saveSession } from '../api/session/saveSession'
import { SESSION_KEY } from '../constants/api'

export function useAccount() {
  const [user, setUser] = useState(() => readSession()?.user ?? null)
  const accountId = user?.account_id ?? null

  const endSession = useCallback(() => {
    clearSession()
    setUser(null)
  }, [])

  useEffect(() => {
    const session = readSession()
    if (!accountId || !session) return undefined
    let active = true

    getMyAccount()
      .then((result) => {
        if (active && result.session_ended && readSession()?.refresh === session.refresh) endSession()
      })
      .catch(() => null)
    return () => {
      active = false
    }
  }, [accountId, endSession])

  useEffect(() => {
    const handleStorage = (event) => {
      if (event.key === SESSION_KEY || event.key === null) setUser(readSession()?.user ?? null)
    }

    window.addEventListener('storage', handleStorage)
    return () => window.removeEventListener('storage', handleStorage)
  }, [])

  const signIn = (session) => {
    saveSession(session)
    setUser(session.user)
  }

  const signOut = async () => {
    const session = readSession()
    endSession()
    if (session) await logout(session.refresh).catch(() => null)
  }

  return { user, signIn, signOut, endSession }
}
