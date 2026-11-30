export interface HeadProps {
  title: string
  description: string
  url: string
  shareImage: string
  shareImageAlt: string
  type?: 'website' | 'article'
  publishedTime?: string
  structuredData?: object
  noIndex?: boolean
}
