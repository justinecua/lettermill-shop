import { useState } from 'react'

export function useSelectedFont() {
  const [selected, setSelected] = useState(null)

  return {
    selected,
    select: setSelected,
    clear: () => setSelected(null),
  }
}
