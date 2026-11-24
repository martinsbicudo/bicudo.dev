import assert from 'node:assert/strict'
import { describe, it } from 'node:test'

import { isPublished, utcDay } from './index.ts'

describe('utcDay', () => {
  it('formats a date as its UTC calendar day', () => {
    assert.equal(utcDay(new Date('2026-12-01T12:00:00Z')), '2026-12-01')
  })

  it('uses the UTC day even when local time is still the previous day', () => {
    assert.equal(utcDay(new Date('2026-12-01T00:30:00Z')), '2026-12-01')
    assert.equal(utcDay(new Date('2026-11-30T23:59:59Z')), '2026-11-30')
  })
})

describe('isPublished', () => {
  it('shows a post dated in the past', () => {
    assert.equal(isPublished('2026-11-24', '2026-12-01'), true)
  })

  it('shows a post on its own date', () => {
    assert.equal(isPublished('2026-12-01', '2026-12-01'), true)
  })

  it('hides a post scheduled for tomorrow', () => {
    assert.equal(isPublished('2026-12-02', '2026-12-01'), false)
  })

  it('hides a post scheduled for next year', () => {
    assert.equal(isPublished('2027-01-05', '2026-12-31'), false)
  })
})
