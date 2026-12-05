import { useEffect, useState } from 'react'
import { THEME_KEY } from '../constants/theme'

export function useTheme() {
  const [theme, setTheme] = useState('light')

  useEffect(() => {
    setTheme(document.documentElement.classList.contains('dark') ? 'dark' : 'light')
  }, [])

  const toggle = () => {
    const nextTheme = theme === 'dark' ? 'light' : 'dark'
    setTheme(nextTheme)
    document.documentElement.classList.toggle('dark', nextTheme === 'dark')
    try {
      localStorage.setItem(THEME_KEY, nextTheme)
    } catch {
      return
    }
  }

  return { theme, toggle }
}
