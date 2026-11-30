import { Head, Logo } from '@Commons'
import Link from 'next/link'
import { TbArrowLeft } from 'react-icons/tb'

import { NOT_FOUND, POST, SHARE_CAPTIONS, SITE } from '~/constants'

import Footer from '../Post/Footer'
import * as S from '../Post/styles'
import * as N from './styles'

const NotFound = () => (
  <>
    <Head
      title={NOT_FOUND.TITLE}
      description={NOT_FOUND.DESCRIPTION}
      url={SITE.DOMAIN}
      shareImage="/images/share/home.jpg"
      shareImageAlt={SHARE_CAPTIONS.home}
      noIndex
    />
    <N.NotFound>
      <S.PostHeader>
        <S.PostLogoBox>
          <Link href="/">
            <Logo alt={POST.LOGO_ALT} />
          </Link>
        </S.PostLogoBox>
        <S.PostDate>{NOT_FOUND.CODE}</S.PostDate>
        <S.PostTitle>{NOT_FOUND.HEADLINE}</S.PostTitle>
        <S.PostDescription>{NOT_FOUND.DESCRIPTION}</S.PostDescription>
      </S.PostHeader>
      <S.PostBackLink href="/" aria-label={POST.FOOTER.BACK_BUTTON_TEXT}>
        <TbArrowLeft aria-hidden />
        <S.PostBackLabel>{POST.FOOTER.BACK_BUTTON_TEXT}</S.PostBackLabel>
      </S.PostBackLink>
    </N.NotFound>
    <Footer />
  </>
)

export default NotFound
