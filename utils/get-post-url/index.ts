import { SITE } from '~/constants'

const getPostUrl = (slug: string) => `${SITE.DOMAIN}/${slug}`

export default getPostUrl
