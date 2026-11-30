/** @type {import('next').NextConfig} */

const nextConfig = {
  reactStrictMode: true,
  compiler: {
    styledComponents: true,
  },
  turbopack: {},
  outputFileTracingIncludes: {
    '/sitemap.xml': ['./posts/**/*'],
  },
}

export default nextConfig
