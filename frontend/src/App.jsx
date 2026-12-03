import DashboardPage from './components/DashboardPage'
import LandingPage from './components/LandingPage'
import LegalPage from './components/LegalPage'
import { useRoute } from './hooks/useRoute'

export default function App() {
  const { page } = useRoute()

  return (
    <div className="min-h-dvh bg-snow text-ink">
      {page === 'dashboard' && <DashboardPage />}
      {page === 'landing' && <LandingPage />}
      {page !== 'dashboard' && page !== 'landing' && <LegalPage pageKey={page} />}
    </div>
  )
}
