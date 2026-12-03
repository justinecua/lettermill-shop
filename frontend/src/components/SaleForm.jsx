import { FIELD_CLASS, PRIMARY_BUTTON_CLASS } from '../constants/classNames'
import { useSaleForm } from '../hooks/useSaleForm'

export default function SaleForm({ bundle, onSaved, onSessionEnded }) {
  const { values, error, notice, busy, handleChange, submit } = useSaleForm(bundle, onSaved, onSessionEnded)

  return (
    <form
      onSubmit={submit}
      noValidate
      aria-label="Bundle sales settings"
      className="flex flex-col gap-4 p-6"
    >
      <h3 className="font-black">Sales settings</h3>
      <div className="grid gap-4 sm:grid-cols-[12rem_1fr]">
        <label className="text-sm font-semibold">
          Price
          <input
            name="price_label"
            maxLength={40}
            value={values.price_label}
            onChange={handleChange}
            className={FIELD_CLASS}
          />
        </label>
        <label className="text-sm font-semibold">
          Polar checkout link
          <input
            name="checkout_url"
            type="url"
            inputMode="url"
            maxLength={500}
            placeholder="https://buy.polar.sh/…"
            value={values.checkout_url}
            onChange={handleChange}
            className={FIELD_CLASS}
          />
        </label>
      </div>
      <p className="text-sm text-muted">
        Upload the bundle ZIP above to your Polar product, then paste its checkout link here. Leave the link empty to show “Coming soon” in the shop.
      </p>
      {error && (
        <p role="alert" className="text-sm font-semibold text-berry">
          {error}
        </p>
      )}
      {notice && (
        <p role="status" className="text-sm font-semibold text-pine-light">
          {notice}
        </p>
      )}
      <div>
        <button type="submit" aria-disabled={busy} className={PRIMARY_BUTTON_CLASS}>
          {busy ? 'Saving…' : 'Save'}
        </button>
      </div>
    </form>
  )
}
