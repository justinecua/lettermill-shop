import { useState } from 'react'

export function useSelectedFont() {
  const [selected, setSelected] = useState(null)

  const openOnClick = (font) => (event) => {
    if (event.button !== 0 || event.metaKey || event.ctrlKey || event.shiftKey || event.altKey) return
    event.preventDefault()
    setSelected(font)
  }

  return {
    selected,
    openOnClick,
    clear: () => setSelected(null),
  }
}
