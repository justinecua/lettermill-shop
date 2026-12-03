import { LOGIN_MISSING } from '../constants/dashboard'

export function validateLogin({ username, password }) {
  return username.trim() && password ? null : LOGIN_MISSING
}
