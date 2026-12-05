import { TEXT_LINK_CLASS } from '../constants/classNames'
import { PREVIEW_COLOR } from '../constants/fonts'
import { FONTS_PATH } from '../constants/seo'
import { MODAL } from '../constants/shop'
import { useModalDialog } from '../hooks/useModalDialog'
import { usePreview } from '../hooks/usePreview'
import BuyButton from './BuyButton'
import MillLoader from './MillLoader'
import PreviewText from './PreviewText'

export default function FontModal({ font, bundle, onClose }) {
  const { dialogRef, close, closeOnBackdrop } = useModalDialog()
  const preview = usePreview(font.slug)

  return (
    <dialog
      ref={dialogRef}
      aria-labelledby="font-modal-title"
      aria-describedby="font-modal-text"
      onClose={onClose}
      onClick={closeOnBackdrop}
      className="m-auto w-[calc(100%-2rem)] max-w-3xl rounded-lg bg-white p-0 text-ink shadow-xl backdrop:bg-ink/50 dark:bg-char dark:text-snow dark:backdrop:bg-black/70"
    >
      <div className="flex items-start justify-between gap-6 px-6 pt-5 sm:px-8">
        <div className="min-w-0 pt-2">
          <h2 id="font-modal-title" className="text-lg font-bold">
            {font.family}
          </h2>
          <p id="font-modal-text" className="mt-1 text-sm text-muted dark:text-snow/60">
            {font.description}
          </p>
        </div>
        <button
          type="button"
          onClick={close}
          className="inline-flex min-h-11 shrink-0 cursor-pointer items-center text-sm font-semibold text-muted hover:text-ink focus-visible:outline-2 focus-visible:outline-offset-2 focus-visible:outline-ink dark:text-snow/60 dark:hover:text-snow dark:focus-visible:outline-snow"
        >
          {MODAL.close}
        </button>
      </div>
      <div className={`grid min-h-48 place-items-center px-6 py-14 sm:min-h-72 sm:px-16 ${PREVIEW_COLOR}`}>
        {preview ? (
          <PreviewText line={preview.phrase} className="w-full" />
        ) : (
          <MillLoader label={MODAL.loading} />
        )}
      </div>
      <div className="flex flex-wrap items-center justify-between gap-x-6 gap-y-1 border-t border-ink/10 px-6 py-3 text-sm sm:px-8 dark:border-snow/10">
        <p className="text-muted dark:text-snow/60">
          {font.character_count} {MODAL.characters} · {MODAL.formats}
        </p>
        <div className="flex flex-wrap items-center gap-x-6">
          <a href={`${FONTS_PATH}/${font.slug}`} className={`inline-flex min-h-11 items-center ${TEXT_LINK_CLASS}`}>
            {MODAL.page}
          </a>
          <BuyButton bundle={bundle} tone="plain" />
        </div>
      </div>
    </dialog>
  )
}
