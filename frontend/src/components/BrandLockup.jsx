import { SITE_NAME } from '../constants/shop'
import BrandMark from './BrandMark'

export default function BrandLockup({ markClassName = 'size-8', textClassName = 'text-2xl' }) {
  return (
    <span className="inline-flex items-center gap-2.5">
      <BrandMark className={markClassName} />
      <span className={`leading-none font-bold tracking-tight lowercase ${textClassName}`}>{SITE_NAME}</span>
    </span>
  )
}
