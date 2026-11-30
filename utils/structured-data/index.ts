import { PERSON, SITE } from '~/constants'

type BlogPostingInput = {
  title: string
  description: string
  date: string
  url: string
  image: string
}

const PERSON_ID = `${SITE.DOMAIN}/#person`
const WEBSITE_ID = `${SITE.DOMAIN}/#website`

const author = {
  '@type': 'Person',
  '@id': PERSON_ID,
  name: PERSON.NAME,
  url: SITE.DOMAIN,
}

export const homeSchema = () => ({
  '@context': 'https://schema.org',
  '@graph': [
    {
      '@type': 'Person',
      '@id': PERSON_ID,
      name: PERSON.NAME,
      url: SITE.DOMAIN,
      jobTitle: PERSON.ROLE,
      sameAs: Object.values(PERSON.PROFILES),
      worksFor: {
        '@type': 'Organization',
        name: PERSON.COMPANY.NAME,
        url: PERSON.COMPANY.URL,
      },
    },
    {
      '@type': 'WebSite',
      '@id': WEBSITE_ID,
      url: SITE.DOMAIN,
      name: PERSON.NAME,
      inLanguage: SITE.LANGUAGE,
      publisher: { '@id': PERSON_ID },
    },
  ],
})

export const blogPostingSchema = (post: BlogPostingInput) => ({
  '@context': 'https://schema.org',
  '@type': 'BlogPosting',
  headline: post.title,
  description: post.description,
  datePublished: post.date,
  dateModified: post.date,
  url: post.url,
  mainEntityOfPage: post.url,
  image: post.image,
  inLanguage: SITE.LANGUAGE,
  author,
  publisher: author,
  isPartOf: { '@id': WEBSITE_ID },
})
