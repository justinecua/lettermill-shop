import { useId } from 'react'
import mark from '../constants/mark.json'

const MILL_SPEEDS = {
  slow: 'motion-safe:animate-mill',
  fast: 'motion-safe:animate-mill-fast',
}

export default function BrandMark({ className = '', speed = 'slow' }) {
  const maskId = useId()
  const { size } = mark
  const [hubX, hubY] = mark.hub
  const hub = `translate(${hubX} ${hubY})`
  const back = `translate(${-hubX} ${-hubY})`

  return (
    <svg viewBox={`0 0 ${size} ${size}`} aria-hidden="true" className={`block shrink-0 overflow-visible fill-current ${className}`}>
      <mask id={maskId} maskUnits="userSpaceOnUse" x="0" y="0" width={size} height={size}>
        <rect width={size} height={size} className="fill-white" />
        <g transform={hub}>
          <g className={MILL_SPEEDS[speed]}>
            <path d={mark.halo} transform={back} className="fill-black" />
          </g>
        </g>
      </mask>
      <path d={mark.tower} mask={`url(#${maskId})`} />
      <g transform={hub}>
        <g className={MILL_SPEEDS[speed]}>
          <path d={mark.sails} transform={back} />
        </g>
      </g>
    </svg>
  )
}
