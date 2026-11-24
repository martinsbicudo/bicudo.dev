import * as blogPosts from '~/utils/blog-posts'
import { utcDay } from '~/utils/post-schedule'

export const getStaticProps = async () => {
  const posts = blogPosts.getAllPosts([
    'slug',
    'title',
    'description',
    'coverImage',
    'date',
    'fixed',
    'wip',
  ])

  return {
    props: { posts, builtOn: utcDay(new Date()) },
  }
}

export { default } from '@Containers/Home'
