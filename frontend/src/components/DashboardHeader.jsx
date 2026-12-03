import { SITE_NAME } from '../constants/shop'

export default function DashboardHeader({ user, onSignOut }) {
  return (
    <header className="bg-night text-snow">
      <div className="mx-auto flex max-w-6xl flex-wrap items-center justify-between gap-3 px-5 py-4">
        <a href="/dashboard" className="font-black">
          {SITE_NAME} <span className="font-semibold text-frost">Dashboard</span>
        </a>
        <div className="flex items-center gap-4 text-sm font-semibold">
          <a href="/" className="hover:text-gold">
            Shop
          </a>
          {user && (
            <>
              <span className="text-frost">{user.username}</span>
              <button
                type="button"
                onClick={onSignOut}
                className="min-h-11 cursor-pointer rounded-full px-3 hover:text-gold focus-visible:outline-2 focus-visible:outline-gold"
              >
                Log out
              </button>
            </>
          )}
        </div>
      </div>
    </header>
  )
}
