import { postSignedIn } from '../client/postSignedIn'

export const getDashboard = () => postSignedIn('/dashboard/')
