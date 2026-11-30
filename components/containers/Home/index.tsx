import { Copyright, Head, Socials } from '@Commons'

import { PERSON, SHARE_CAPTIONS, SITE } from '~/constants'
import { homeSchema } from '~/utils/structured-data'

import Header from './Header'
import { HomeProps } from './interface'
import OpenSourceList from './OpenSourceList'
import PostList from './PostList'
import Schedule from './Schedule'
import SideProjectList from './SideProjectList'
import * as S from './styles'

const Home = ({ posts, builtOn }: HomeProps) => {
  const pageTitle = `${PERSON.NAME} | Senior Frontend Engineer`
  const description =
    'Victor Bicudo is a senior frontend engineer and co-founder of Klap. Notes on building products, AI and developer experience.'

  return (
    <>
      <Head
        title={pageTitle}
        description={description}
        url={SITE.DOMAIN}
        shareImage="/images/share/home.jpg"
        shareImageAlt={SHARE_CAPTIONS.home}
        structuredData={homeSchema()}
      />
      <S.Home>
        <S.HomeContainer>
          <S.HomeTop>
            <Header />
            <SideProjectList />
            <Schedule />
            <S.HomeTopBottom>
              <S.HomeSocialsBox>
                <Socials withScheduleResponsive />
              </S.HomeSocialsBox>
              <S.HomeSidebarCopyright>
                <Copyright />
              </S.HomeSidebarCopyright>
            </S.HomeTopBottom>
          </S.HomeTop>
          <S.HomeBottom>
            <OpenSourceList />
            <PostList posts={posts} builtOn={builtOn} />
            <S.HomeFooterCopyright>
              <Copyright />
            </S.HomeFooterCopyright>
          </S.HomeBottom>
        </S.HomeContainer>
      </S.Home>
    </>
  )
}

export default Home
