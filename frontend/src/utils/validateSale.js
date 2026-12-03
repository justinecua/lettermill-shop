import { BAD_CHECKOUT_URL, PRICE_MISSING, PRICE_TOO_LONG } from '../constants/dashboard'

const MAX_PRICE_LENGTH = 40

export function validateSale({ price_label, checkout_url }) {
  const price = price_label.trim()
  const url = checkout_url.trim()
  if (!price) return PRICE_MISSING
  if (price.length > MAX_PRICE_LENGTH) return PRICE_TOO_LONG
  if (url && (!url.startsWith('https://') || /\s/.test(url))) return BAD_CHECKOUT_URL
  return null
}
