export type SitemapEntry = {
  url: string
  lastModified?: string
}

const escapeXml = (value: string) =>
  value
    .replace(/&/g, '&amp;')
    .replace(/</g, '&lt;')
    .replace(/>/g, '&gt;')
    .replace(/"/g, '&quot;')
    .replace(/'/g, '&apos;')

const toUrlNode = ({ url, lastModified }: SitemapEntry) => {
  const lastmod = lastModified
    ? `<lastmod>${escapeXml(lastModified)}</lastmod>`
    : ''
  return `<url><loc>${escapeXml(url)}</loc>${lastmod}</url>`
}

export const buildSitemap = (entries: readonly SitemapEntry[]) =>
  [
    '<?xml version="1.0" encoding="UTF-8"?>',
    '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">',
    ...entries.map(toUrlNode),
    '</urlset>',
  ].join('\n')
