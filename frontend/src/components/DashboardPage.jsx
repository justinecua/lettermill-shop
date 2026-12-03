import { useAccount } from '../hooks/useAccount'
import DashboardHeader from './DashboardHeader'
import LoginPanel from './LoginPanel'
import OwnerDashboard from './OwnerDashboard'

export default function DashboardPage() {
  const { user, signIn, signOut, endSession } = useAccount()

  return (
    <>
      <DashboardHeader user={user} onSignOut={signOut} />
      {user ? <OwnerDashboard key={user.account_id} onSessionEnded={endSession} /> : <LoginPanel onSignedIn={signIn} />}
    </>
  )
}
