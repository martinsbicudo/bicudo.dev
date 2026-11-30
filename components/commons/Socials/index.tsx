import { ContactModal } from '@Commons'
import { useState } from 'react'
import {
  TbArrowRight,
  TbBrandGithub,
  TbBrandLinkedin,
  TbMail,
} from 'react-icons/tb'

import { HOME, PERSON } from '~/constants'

import { SocialsProps } from './interface'
import * as S from './styles'

const Socials = ({
  withSchedule = true,
  withScheduleResponsive = false,
}: SocialsProps) => {
  const [isContactOpen, setIsContactOpen] = useState(false)

  return (
    <S.Socials>
      <S.SocialsLinks>
        <li>
          <S.SocialsLink
            href={PERSON.PROFILES.LINKEDIN}
            target="_blank"
            rel="noreferrer"
          >
            <TbBrandLinkedin aria-hidden />
            LinkedIn
          </S.SocialsLink>
        </li>
        <li>
          <S.SocialsLink
            href={PERSON.PROFILES.GITHUB}
            target="_blank"
            rel="noreferrer"
          >
            <TbBrandGithub aria-hidden />
            GitHub
          </S.SocialsLink>
        </li>
        <li>
          <S.SocialsLink
            as="button"
            type="button"
            onClick={() => setIsContactOpen(true)}
          >
            <TbMail aria-hidden />
            Email
          </S.SocialsLink>
        </li>
      </S.SocialsLinks>
      {withSchedule && (
        <S.SocialsSchedule
          $withResponsive={withScheduleResponsive}
          href="https://appt.link/bicudo"
          target="_blank"
          rel="noreferrer"
        >
          {HOME.SCHEDULE.BUTTON_TEXT}
          <TbArrowRight aria-hidden />
        </S.SocialsSchedule>
      )}
      <ContactModal
        isOpen={isContactOpen}
        onClose={() => setIsContactOpen(false)}
      />
    </S.Socials>
  )
}

export default Socials
