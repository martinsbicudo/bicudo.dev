export { default } from '@Containers/NotFound'

// Without getStaticProps, Vercel served the 500 page for every unknown URL.
export const getStaticProps = async () => ({ props: {} })
