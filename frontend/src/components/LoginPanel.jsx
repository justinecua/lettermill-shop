import { CARD_CLASS, FIELD_CLASS, PRIMARY_BUTTON_CLASS } from '../constants/classNames'
import { useLoginForm } from '../hooks/useLoginForm'

export default function LoginPanel({ onSignedIn }) {
  const { values, error, busy, handleChange, submit } = useLoginForm(onSignedIn)

  return (
    <main className="px-5">
      <form onSubmit={submit} noValidate className={`mx-auto mt-24 flex max-w-md flex-col gap-4 p-8 ${CARD_CLASS}`}>
        <h1 className="text-2xl font-black">Owner dashboard</h1>
        <p className="text-muted">Log in with the owner account to see and download the fonts.</p>
        <label className="text-sm font-semibold">
          Username or email
          <input
            name="username"
            autoComplete="username"
            maxLength={254}
            value={values.username}
            onChange={handleChange}
            className={FIELD_CLASS}
          />
        </label>
        <label className="text-sm font-semibold">
          Password
          <input
            name="password"
            type="password"
            autoComplete="current-password"
            value={values.password}
            onChange={handleChange}
            className={FIELD_CLASS}
          />
        </label>
        {error && (
          <p role="alert" className="text-sm font-semibold text-berry">
            {error}
          </p>
        )}
        <button type="submit" aria-disabled={busy} className={PRIMARY_BUTTON_CLASS}>
          {busy ? 'Logging in…' : 'Log in'}
        </button>
      </form>
    </main>
  )
}
