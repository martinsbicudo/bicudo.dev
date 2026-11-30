import { GetServerSideProps } from 'next'

import { SITE } from '~/constants'
import * as blogPosts from '~/utils/blog-posts'
import getPostUrl from '~/utils/get-post-url'
import { isPublished, utcDay } from '~/utils/post-schedule'
import { buildSitemap } from '~/utils/sitemap'

export const getServerSideProps: GetServerSideProps = async ({ res }) => {
  const today = utcDay(new Date())
  const posts = blogPosts
    .getAllPosts(['slug', 'date'])
    .filter((post) => isPublished(post.date, today))
    .sort((a, b) => (a.date > b.date ? -1 : 1))

  const xml = buildSitemap([
    { url: SITE.DOMAIN, lastModified: posts[0]?.date },
    ...posts.map((post) => ({
      url: getPostUrl(post.slug),
      lastModified: post.date,
    })),
  ])

  res.setHeader('Content-Type', 'application/xml; charset=utf-8')
  res.setHeader(
    'Cache-Control',
    'public, s-maxage=3600, stale-while-revalidate=86400',
  )
  res.end(xml)

  return { props: {} }
}

const Sitemap = () => null

export default Sitemap
