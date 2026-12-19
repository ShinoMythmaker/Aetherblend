import { defineConfig } from 'vitepress'
import { REPO_URL, applyFactsToData, factsPlugin, loadFacts } from './facts.mts'

const facts = await loadFacts(process.argv.includes('build'))

export default defineConfig({
  title: 'AetherBlend',
  description: 'A toolkit for FFXIV modding and creative work in Blender.',
  lang: 'en-US',
  appearance: 'dark',
  cleanUrls: true,
  head: [['link', { rel: 'icon', href: '/img/logo.png' }]],

  markdown: {
    config: (md) => md.use(factsPlugin(facts)),
  },
  transformPageData: (pageData) => {
    pageData.frontmatter = applyFactsToData(pageData.frontmatter, facts)
  },

  themeConfig: {
    logo: '/img/logo.png',
    siteTitle: false,
    search: { provider: 'local' },
    socialLinks: [{ icon: 'github', link: REPO_URL }],
    footer: {
      message: 'Not affiliated with or endorsed by Square Enix.',
      copyright: 'AetherBlend by <a href="https://mythmaker-studio.com/">Mythmaker Studio</a>',
    },

    nav: [
      { text: 'Guides', link: '/guides/installation', activeMatch: '/guides/' },
      { text: 'Wiki', link: '/wiki/aetherblend-wiki', activeMatch: '/wiki/' },
      { text: 'Development', link: '/development/development-guide', activeMatch: '/development/' },
      { text: 'Studio', link: 'https://mythmaker-studio.com/' },
      { text: 'Download', link: `${REPO_URL}/releases/latest` },
    ],

    sidebar: [
      {
        text: 'Guides',
        items: [
          { text: 'Installation', link: '/guides/installation' },
          { text: 'Resources', link: '/guides/resources' },
        ],
      },
      {
        text: 'Wiki',
        items: [{ text: 'AetherBlend Wiki', link: '/wiki/aetherblend-wiki' }],
      },
      {
        text: 'Development',
        items: [
          { text: 'Development Guide', link: '/development/development-guide' },
          { text: 'Documenting Guide', link: '/development/documenting-guide' },
          { text: 'Style Guide', link: '/development/style-guide' },
        ],
      },
    ],
  },
})
