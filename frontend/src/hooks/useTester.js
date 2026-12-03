import { useState } from 'react'
import { DEFAULT_SIZE_INDEX, DEFAULT_TEST_TEXT, TESTER_SIZES } from '../constants/tester'

export function useTester() {
  const [text, setText] = useState(DEFAULT_TEST_TEXT)
  const [sizeIndex, setSizeIndex] = useState(DEFAULT_SIZE_INDEX)

  const handleText = (event) => setText(event.target.value)
  const handleSize = (event) => setSizeIndex(Number(event.target.value))

  return { text, size: TESTER_SIZES[sizeIndex], sizeIndex, handleText, handleSize }
}
