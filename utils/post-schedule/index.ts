import { useSyncExternalStore } from 'react'

export const utcDay = (now: Date) => now.toISOString().slice(0, 10)

export const isPublished = (date: string, today: string) => date <= today

const showsScheduledPosts = process.env.NODE_ENV === 'development'

const neverChanges = () => () => undefined

export function usePublishedPosts<T extends { date: string }>(
  posts: readonly T[],
  builtOn: string,
) {
  const today = useSyncExternalStore(
    neverChanges,
    () => utcDay(new Date()),
    () => builtOn,
  )
  if (showsScheduledPosts) return posts
  return posts.filter((post) => isPublished(post.date, today))
}
