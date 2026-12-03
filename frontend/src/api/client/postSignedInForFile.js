import { LOGIN_REQUIRED } from '../../constants/api'
import { readSession } from '../session/readSession'
import { postForFile } from './postForFile'
import { refreshAccessToken } from './refreshAccessToken'

export async function postSignedInForFile(path, body = {}) {
  const session = readSession()
  if (!session) return { error: LOGIN_REQUIRED, session_ended: true }

  const result = await postForFile(path, body, session.access)
  if (result.status !== 401) return result

  const refreshed = await refreshAccessToken(session)
  return refreshed.error ? refreshed : postForFile(path, body, refreshed.access)
}
