import { postSignedInForFile } from '../client/postSignedInForFile'

export const getFontFile = (slug, kind) => postSignedInForFile('/font-file/', { slug, kind })
