import { useEffect, useState } from 'react'
import { getFontFile } from '../api/catalog/getFontFile'
import { FONT_FAMILIES } from '../constants/fonts'

export function useFontFaces(fonts, onSessionEnded) {
  const [loaded, setLoaded] = useState({})
  const slugs = fonts?.map((font) => font.slug).join(',') ?? ''

  useEffect(() => {
    if (!slugs) return undefined
    let active = true
    const faces = []

    const load = async (slug) => {
      try {
        const result = await getFontFile(slug, 'woff2')
        if (result.session_ended) return onSessionEnded()
        if (result.error) throw new Error(result.error)
        const face = new FontFace(FONT_FAMILIES[slug], await result.blob.arrayBuffer())
        await face.load()
        if (!active) return null
        document.fonts.add(face)
        faces.push(face)
        setLoaded((current) => ({ ...current, [slug]: true }))
      } catch {
        if (active) setLoaded((current) => ({ ...current, [slug]: false }))
      }
      return null
    }

    slugs.split(',').forEach(load)
    return () => {
      active = false
      faces.forEach((face) => document.fonts.delete(face))
    }
  }, [slugs, onSessionEnded])

  return loaded
}
