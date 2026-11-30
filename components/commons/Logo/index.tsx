import NextImage from 'next/image'

import { LogoProps } from './interface'

const Logo = ({ alt = '' }: LogoProps) => (
  <NextImage src="/images/logo.svg" alt={alt} width="26" height="26" />
)

export default Logo
