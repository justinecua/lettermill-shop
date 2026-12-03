import { REQUEST_TIMEOUT } from '../../constants/api'

export async function getPreview(slug) {
  const response = await fetch(`/previews/${slug}.json`, { signal: AbortSignal.timeout(REQUEST_TIMEOUT) })
  return response.ok ? response.json() : null
}
