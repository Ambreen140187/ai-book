import React from 'react';
import clsx from 'clsx';
import { useLocation } from '@docusaurus/router';
import { useBaseUrlUtils } from '@docusaurus/useBaseUrl';
import { translate } from '@docusaurus/Translate';
import styles from './UrduFooter.module.css';

function FooterLink({ to, href, label, prependBaseUrlToHref, ...props }) {
  const { baseUrl } = useBaseUrlUtils();
  const resolvedTo = to ? baseUrl + to.replace(/^\//, '') : undefined;
  const resolvedHref = href
    ? prependBaseUrlToHref
      ? baseUrl + href
      : href
    : undefined;

  return (
    <a
      className="footer__link-item"
      {...(resolvedHref
        ? {
            href: resolvedHref,
            target: '_blank',
            rel: 'noopener noreferrer',
          }
        : {
            href: resolvedTo,
          })}
      {...props}>
      {label}
    </a>
  );
}

function UrduFooter() {
  const { pathname } = useLocation();
  const isUrduLocale = pathname.startsWith('/ur');

  // Only show this custom footer on Urdu locale pages
  if (!isUrduLocale) {
    return null;
  }

  // Hide the default footer by adding a CSS class
  React.useEffect(() => {
    const defaultFooter = document.querySelector('footer');
    if (defaultFooter) {
      defaultFooter.style.display = 'none';
    }

    // Clean up function to restore default footer when component unmounts
    return () => {
      if (defaultFooter) {
        defaultFooter.style.display = '';
      }
    };
  }, []);

  const multiColumnFooterLinks = [
    {
      title: translate({ id: 'footer.content', message: 'مواد' }),
      items: [
        {
          label: translate({ id: 'footer.book', message: 'کتاب' }),
          to: '/ur/docs/intro',
        },
        {
          label: translate({ id: 'footer.about', message: 'کے بارے میں' }),
          to: '/ur/about',
        },
      ],
    },
    {
      title: translate({ id: 'footer.community', message: 'کمیونٹی' }),
      items: [
        {
          label: translate({ id: 'footer.github', message: 'گیتھب' }),
          href: 'https://github.com/your-username/ai-native-book',
        },
      ],
    },
    {
      title: translate({ id: 'footer.more', message: 'مزید' }),
      items: [
        {
          label: translate({ id: 'footer.contact', message: 'رابطہ' }),
          to: '/ur/contact',
        },
      ],
    },
  ];

  return (
    <footer
      className={clsx('footer', 'footer--dark')}
      dir="rtl" // Right-to-left direction for Urdu
    >
      <div className="container container-fluid">
        <div className="row footer__links">
          {multiColumnFooterLinks.map((column) => (
            <div className="col footer__col" key={column.title}>
              <h4 className="footer__title">{column.title}</h4>
              <ul className="footer__items">
                {column.items.map((item) => (
                  <li key={item.to || item.href} className="footer__item">
                    <FooterLink {...item} />
                  </li>
                ))}
              </ul>
            </div>
          ))}
        </div>
        <div className="footer__bottom text--center">
          <div className="footer__copyright">
            {`Copyright © ${new Date().getFullYear()} AI-Native Book. Built with Docusaurus.`}
          </div>
        </div>
      </div>
    </footer>
  );
}

export default UrduFooter;