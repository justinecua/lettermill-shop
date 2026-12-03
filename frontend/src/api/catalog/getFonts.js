import { post } from '../client/post'

export const getFonts = () => post('/get-fonts/')
