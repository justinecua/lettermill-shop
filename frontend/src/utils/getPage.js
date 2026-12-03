import { LEGAL_PAGES } from '../constants/legal'

export function getPage(pathname) {
  if (pathname === '/dashboard' || pathname.startsWith('/dashboard/')) return 'dashboard'
  const legal = LEGAL_PAGES.find((page) => page.path === pathname.replace(/\/$/, ''))
  return legal ? legal.key : 'landing'
}
