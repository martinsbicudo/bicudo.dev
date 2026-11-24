import { PostType } from '@Containers/PostItem/interface'

export interface HomeProps {
  posts: PostType[]
  builtOn: string
  locale: string
}
