import assert from 'node:assert/strict'
import { describe, it } from 'node:test'

import { buildSitemap } from './index.ts'

describe('buildSitemap', () => {
  it('lists every entry with its last modified date', () => {
    const xml = buildSitemap([
      { url: 'https://bicudo.dev', lastModified: '2026-11-24' },
      { url: 'https://bicudo.dev/hello-world', lastModified: '2026-04-19' },
    ])
    assert.match(xml, /^<\?xml version="1.0" encoding="UTF-8"\?>/)
    assert.match(
      xml,
      /<url><loc>https:\/\/bicudo.dev\/hello-world<\/loc><lastmod>2026-04-19<\/lastmod><\/url>/,
    )
  })

  it('omits lastmod when the entry has no date', () => {
    assert.match(
      buildSitemap([{ url: 'https://bicudo.dev' }]),
      /<url><loc>https:\/\/bicudo.dev<\/loc><\/url>/,
    )
  })

  it('escapes characters that are not valid in XML', () => {
    assert.match(
      buildSitemap([{ url: 'https://bicudo.dev/?a=1&b=2' }]),
      /<loc>https:\/\/bicudo.dev\/\?a=1&amp;b=2<\/loc>/,
    )
  })
})
