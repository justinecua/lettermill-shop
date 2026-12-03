import { postSignedInForFile } from '../client/postSignedInForFile'

export const getBundleFile = () => postSignedInForFile('/bundle-file/', {})
