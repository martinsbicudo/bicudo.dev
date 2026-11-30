import NextHead from 'next/head'

import { SITE } from '~/constants'
import serializeSchema from '~/utils/serialize-schema'

import { HeadProps } from './interface'

const SHARE_IMAGE = { WIDTH: '1200', HEIGHT: '630' }

const Head = ({
  title,
  description,
  url,
  shareImage,
  shareImageAlt,
  type = 'website',
  publishedTime,
  structuredData,
  noIndex = false,
}: HeadProps) => {
  const image = `${SITE.DOMAIN}${shareImage}`

  return (
    <NextHead>
      <title>{title}</title>
      <meta name="description" content={description} />
      {noIndex ? (
        <meta name="robots" content="noindex" />
      ) : (
        <link rel="canonical" href={url} />
      )}
      <meta property="og:type" content={type} />
      <meta property="og:locale" content={SITE.LOCALE} />
      <meta property="og:url" content={url} />
      <meta property="og:title" content={title} />
      <meta property="og:description" content={description} />
      <meta property="og:image" content={image} />
      <meta property="og:image:type" content="image/jpeg" />
      <meta property="og:image:width" content={SHARE_IMAGE.WIDTH} />
      <meta property="og:image:height" content={SHARE_IMAGE.HEIGHT} />
      <meta property="og:image:alt" content={shareImageAlt} />
      {publishedTime && (
        <meta property="article:published_time" content={publishedTime} />
      )}
      {type === 'article' && (
        <meta property="article:author" content={SITE.DOMAIN} />
      )}
      <meta name="twitter:title" content={title} />
      <meta name="twitter:description" content={description} />
      <meta name="twitter:image" content={image} />
      <meta name="twitter:image:alt" content={shareImageAlt} />
      {structuredData && (
        <script
          type="application/ld+json"
          dangerouslySetInnerHTML={{ __html: serializeSchema(structuredData) }}
        />
      )}
    </NextHead>
  )
}

export default Head
