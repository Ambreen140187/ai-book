const lightCodeTheme = require('prism-react-renderer/themes/github');
const darkCodeTheme = require('prism-react-renderer/themes/dracula');

// With JSDoc @type annotations, IDEs can provide config autocompletion
/** @type {import('@docusaurus/types').DocusaurusConfig} */
(module.exports = {
  title: 'AI-Native Book',
  tagline: 'Exploring the Future of AI-First Applications',
  url: 'https://your-ai-native-book.github.io',
  baseUrl: '/',
  onBrokenLinks: 'warn',
  onBrokenMarkdownLinks: 'warn',
  favicon: 'img/favicon.ico',
  organizationName: 'your-username', // Usually your GitHub org/user name.
  projectName: 'ai-native-book', // Usually your repo name.

  i18n: {
    defaultLocale: 'en',
    locales: ['en', 'ur'],
    localeConfigs: {
      en: {
        label: 'English',
        direction: 'ltr',
      },
      ur: {
        label: 'اردو',
        direction: 'rtl',
      },
    },
  },
  presets: [
    [
      '@docusaurus/preset-classic',
      /** @type {import('@docusaurus/preset-classic').Options} */
      ({
        docs: {
          sidebarPath: require.resolve('./sidebars.js'),
          // Please change this to your repo.
          editUrl: 'https://github.com/your-username/ai-native-book/edit/main/website/',
          routeBasePath: '/docs', // Serve docs at /docs path
          showLastUpdateTime: true,
          editCurrentVersion: true,
        },
        blog: false, // Disable blog for now
        theme: {
          customCss: require.resolve('./src/css/custom.css'),
        },
      }),
    ],
  ],

  plugins: [
    [
      require.resolve('@docusaurus/plugin-ideal-image'),
      {
        quality: 70,
        max: 1030, // max resized image's size.
        min: 640, // min resized image's size. if original is lower, use that size.
        steps: 2, // the max number of images generated between min and max (inclusive)
        disableInDev: false,
      },
    ],
  ],

  themeConfig:
    /** @type {import('@docusaurus/preset-classic').ThemeConfig} */
    ({
      image: 'img/ai-native-book-social-card.jpg', // For social sharing
      metadata: [
        {name: 'viewport', content: 'width=device-width, initial-scale=1.0, viewport-fit=cover'},
        {name: 'theme-color', content: '#667eea'},
        {name: 'mobile-web-app-capable', content: 'yes'},
        {name: 'apple-mobile-web-app-title', content: 'AI-Native Book'},
        {name: 'apple-mobile-web-app-status-bar-style', content: 'default'},
        {name: 'description', content: 'AI-Native Book - Exploring the Future of AI-First Applications'},
        {name: 'keywords', content: 'AI, artificial intelligence, machine learning, docusaurus, documentation'},
        {name: 'author', content: 'AI-Native Book Team'},
        {name: 'og:type', content: 'website'},
        {name: 'og:title', content: 'AI-Native Book'},
        {name: 'og:description', content: 'Exploring the Future of AI-First Applications'},
        {name: 'og:image', content: 'img/ai-native-book-social-card.jpg'},
        {name: 'twitter:card', content: 'summary_large_image'},
        {name: 'twitter:title', content: 'AI-Native Book'},
        {name: 'twitter:description', content: 'Exploring the Future of AI-First Applications'},
        {name: 'twitter:image', content: 'img/ai-native-book-social-card.jpg'},
      ],
      colorMode: {
        defaultMode: 'light',
        disableSwitch: false,
        respectPrefersColorScheme: true,
      },
      // Optimize bundle size by configuring Prism only for needed languages
      prism: {
        theme: lightCodeTheme,
        darkTheme: darkCodeTheme,
        defaultLanguage: 'javascript',
        additionalLanguages: ['python', 'json', 'bash', 'typescript', 'jsx', 'tsx'],
      },
      navbar: {
        title: 'AI-Native Book',
        logo: {
          alt: 'AI-Native Book Logo',
          src: 'img/logo.svg',
          srcDark: 'img/logo-dark.svg', // Add dark mode logo if available
          width: 32,
          height: 32,
        },
        items: [
          {
            type: 'doc',
            docId: 'intro',
            
            position: 'left',
          },
          {to: '/about', position: 'left'},
          {to: '/contact', position: 'left'},
          {
            type: 'localeDropdown',
            position: 'left',
          },
          {
            href: 'https://github.com/your-username/ai-native-book',
            label: 'GitHub',
            position: 'right',
          },
        ],
        hideOnScroll: true, // Hide navbar on scroll for better mobile experience
      },
      footer: {
        style: 'dark',
        links: [
          {
            title: 'Content',
            items: [
              {
                label: 'Book',
                to: '/docs/intro',
              },
              {
                label: 'About',
                to: '/about',
              },
            ],
          },
          {
            title: 'Community',
            items: [
              {
                label: 'GitHub',
                href: 'https://github.com/your-username/ai-native-book',
              },
            ],
          },
          {
            title: 'More',
            items: [
              {
                label: 'Contact',
                to: '/contact',
              },
            ],
          },
        ],
        copyright: `Copyright © ${new Date().getFullYear()} AI-Native Book. Built with Docusaurus.`,
      },
      prism: {
        theme: lightCodeTheme,
        darkTheme: darkCodeTheme,
      },
    }),
});

