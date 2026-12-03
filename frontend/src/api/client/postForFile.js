import { API_URL, FALLBACK_ERROR, REQUEST_TIMEOUT } from '../../constants/api'
import { getFileName } from '../../utils/getFileName'

export async function postForFile(path, body = {}, access = null) {
  const response = await fetch(`${API_URL}${path}`, {
    method: 'POST',
    headers: {
      'Content-Type': 'application/json',
      ...(access && { Authorization: `Bearer ${access}` }),
    },
    body: JSON.stringify(body),
    signal: AbortSignal.timeout(REQUEST_TIMEOUT),
  })
  const isJson = response.headers.get('Content-Type')?.includes('application/json')

  if (response.ok && !isJson) {
    return { blob: await response.blob(), name: getFileName(response.headers.get('Content-Disposition')) }
  }
  const data = await response.json().catch(() => null)
  return { ...data, error: data?.error || data?.detail || FALLBACK_ERROR, status: response.status }
}
