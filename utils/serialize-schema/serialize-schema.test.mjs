import assert from 'node:assert/strict'
import { describe, it } from 'node:test'

import serializeSchema from './index.ts'

describe('serializeSchema', () => {
  it('serializes a schema that parses back to the same object', () => {
    const schema = {
      '@type': 'BlogPosting',
      headline: 'Review Is the Bottleneck',
    }
    assert.deepEqual(JSON.parse(serializeSchema(schema)), schema)
  })

  it('cannot close the script tag it is rendered into', () => {
    const output = serializeSchema({
      headline: '</script><script>alert(1)</script>',
    })
    assert.equal(output.includes('<'), false)
    assert.equal(
      JSON.parse(output).headline,
      '</script><script>alert(1)</script>',
    )
  })

  it('keeps non-ASCII text such as em dashes intact', () => {
    assert.equal(
      JSON.parse(serializeSchema({ name: 'Victor Bicudo — home' })).name,
      'Victor Bicudo — home',
    )
  })
})
