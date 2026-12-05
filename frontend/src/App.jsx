import CategoryPage from './components/CategoryPage'
import DashboardPage from './components/DashboardPage'
import FontPage from './components/FontPage'
import LandingPage from './components/LandingPage'
import LegalPage from './components/LegalPage'
import NotFoundPage from './components/NotFoundPage'
import PageLoader from './components/PageLoader'
import { useRoute } from './hooks/useRoute'

export default function App({ path }) {
  const { page } = useRoute(path)

  return (
    <div className="min-h-dvh bg-snow text-ink">
      {page.name === 'dashboard' && <DashboardPage />}
      {page.name === 'landing' && <LandingPage />}
      {page.name === 'legal' && <LegalPage pageKey={page.key} />}
      {page.name === 'font' && <FontPage key={page.key} slug={page.key} />}
      {page.name === 'category' && <CategoryPage key={page.key} category={page.key} />}
      {page.name === 'not-found' && <NotFoundPage />}
      {page.name !== 'dashboard' && <PageLoader />}
    </div>
  )
}
