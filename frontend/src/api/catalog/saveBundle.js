import { postSignedIn } from '../client/postSignedIn'

export const saveBundle = (body) => postSignedIn('/save-bundle/', body)
