import { CARD_CLASS, FILE_BUTTON_CLASS } from '../constants/classNames'
import { formatBytes } from '../utils/formatBytes'
import SaleForm from './SaleForm'

export default function BundlePanel({ bundle, downloading, onDownloadBundle, onSaved, onSessionEnded }) {
  const busy = downloading === 'bundle'

  return (
    <section aria-labelledby="bundle-title" className={`overflow-hidden ${CARD_CLASS}`}>
      <div className="flex flex-wrap items-start justify-between gap-4 border-b border-ink/5 p-6">
        <div>
          <h2 id="bundle-title" className="text-xl font-black">
            Font bundle
          </h2>
          <p className="mt-1 max-w-xl text-muted">The shop sells every font together as one bundle.</p>
        </div>
        <dl className="flex gap-6 text-sm">
          <div>
            <dt className="text-muted">Price</dt>
            <dd className="font-bold">{bundle.price_label}</dd>
          </div>
          <div>
            <dt className="text-muted">Checkout</dt>
            <dd className={`font-bold ${bundle.checkout_url ? 'text-pine-light' : 'text-berry'}`}>
              {bundle.checkout_url ? 'Connected' : 'Not connected'}
            </dd>
          </div>
          <div>
            <dt className="text-muted">Fonts</dt>
            <dd className="font-bold">{bundle.font_count}</dd>
          </div>
        </dl>
      </div>
      <div className="p-6 pb-0">
        <button
          type="button"
          onClick={onDownloadBundle}
          aria-disabled={busy || bundle.file.size == null}
          className={FILE_BUTTON_CLASS}
        >
          {busy ? 'Downloading…' : `Download bundle ZIP · ${formatBytes(bundle.file.size)}`}
        </button>
      </div>
      <SaleForm bundle={bundle} onSaved={onSaved} onSessionEnded={onSessionEnded} />
    </section>
  )
}
