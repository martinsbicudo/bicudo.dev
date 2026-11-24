import { Eyebrow } from '@Commons'

import { usePublishedPosts } from '~/utils/post-schedule'

import PostItem from '../PostItem'
import { PostsListProps } from './interface'
import * as S from './styles'

const PostsList = ({ posts, builtOn }: PostsListProps) => {
  const publishedPosts = usePublishedPosts(posts, builtOn)

  return (
    <S.PostsSection>
      <Eyebrow>Writing</Eyebrow>
      <S.PostsList>
        {publishedPosts.map(
          ({
            slug,
            title,
            description,
            coverImage,
            date,
            fixed,
            wip = false,
          }) => (
            <PostItem
              key={slug}
              slug={slug}
              title={title}
              description={description}
              coverImage={coverImage}
              date={date}
              fixed={fixed}
              wip={wip}
            />
          ),
        )}
      </S.PostsList>
    </S.PostsSection>
  )
}

export default PostsList
