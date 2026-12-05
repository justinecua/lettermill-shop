import { usePageLoader } from '../hooks/usePageLoader'
import MillLoader from './MillLoader'

export default function PageLoader() {
  const phase = usePageLoader()

  if (phase === 'gone') return null

  return (
    <div
      aria-hidden="true"
      className={`fixed inset-0 z-50 grid animate-loader-out place-items-center bg-snow text-ink transition-opacity duration-300 dark:bg-coal dark:text-snow ${phase === 'leaving' ? 'opacity-0' : ''}`}
    >
      <MillLoader className="scale-150" />
    </div>
  )
}
