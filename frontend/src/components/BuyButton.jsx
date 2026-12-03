import {
  BUY_BUTTON_CLASS,
  BUY_BUTTON_LIGHT_CLASS,
  PLAIN_BUY_CLASS,
  PLAIN_SOON_CLASS,
  SOON_BUTTON_CLASS,
} from '../constants/classNames'
import { COMING_SOON } from '../constants/shop'
import ArrowIcon from './ArrowIcon'

const LINK_CLASSES = { berry: BUY_BUTTON_CLASS, light: BUY_BUTTON_LIGHT_CLASS, plain: PLAIN_BUY_CLASS }

export default function BuyButton({ bundle, tone = 'berry', compact = false }) {
  const plain = tone === 'plain'
  const soonClass = plain ? PLAIN_SOON_CLASS : SOON_BUTTON_CLASS

  if (!bundle) {
    return (
      <span aria-hidden="true" className={`${soonClass} invisible`}>
        {COMING_SOON}
      </span>
    )
  }

  const label = compact
    ? `Buy all · ${bundle.price_label}`
    : plain
      ? `Get all ${bundle.font_count} fonts for ${bundle.price_label}`
      : `Get all ${bundle.font_count} fonts · ${bundle.price_label}`

  if (!bundle.checkout_url) {
    return (
      <span aria-disabled="true" title="Checkout opens soon" className={soonClass}>
        {label}
        <span className="sr-only"> ({COMING_SOON})</span>
      </span>
    )
  }

  return (
    <a href={bundle.checkout_url} className={LINK_CLASSES[tone] ?? BUY_BUTTON_CLASS}>
      {label}
      {plain && <ArrowIcon />}
    </a>
  )
}
