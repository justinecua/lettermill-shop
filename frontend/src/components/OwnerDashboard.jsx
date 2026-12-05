import { useDashboard } from '../hooks/useDashboard'
import { useDownload } from '../hooks/useDownload'
import { useFontFaces } from '../hooks/useFontFaces'
import { useTester } from '../hooks/useTester'
import BundlePanel from './BundlePanel'
import FontPanel from './FontPanel'
import MillLoader from './MillLoader'
import TesterBar from './TesterBar'

export default function OwnerDashboard({ onSessionEnded }) {
  const { fonts, bundle, error, loading, updateBundle } = useDashboard(onSessionEnded)
  const loaded = useFontFaces(fonts, onSessionEnded)
  const tester = useTester()
  const download = useDownload(onSessionEnded)

  return (
    <main className="mx-auto flex max-w-6xl flex-col gap-8 px-5 py-10">
      {loading && <MillLoader label="Loading fonts…" className="py-24 text-ink" />}
      {(error || download.error) && (
        <p role="alert" className="font-semibold text-berry">
          {error || download.error}
        </p>
      )}
      {bundle && (
        <BundlePanel
          bundle={bundle}
          downloading={download.downloading}
          onDownloadBundle={download.downloadBundle}
          onSaved={updateBundle}
          onSessionEnded={onSessionEnded}
        />
      )}
      {fonts?.length > 0 && (
        <TesterBar
          text={tester.text}
          size={tester.size}
          sizeIndex={tester.sizeIndex}
          onText={tester.handleText}
          onSize={tester.handleSize}
        />
      )}
      {fonts?.map((font) => (
        <FontPanel
          key={font.slug}
          font={font}
          ready={loaded[font.slug]}
          text={tester.text}
          size={tester.size}
          downloading={download.downloading}
          onDownloadFont={download.downloadFont}
        />
      ))}
    </main>
  )
}
