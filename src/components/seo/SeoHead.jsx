import { useEffect } from 'react';
import { useLocation } from 'react-router-dom';
import {
  DEFAULT_OG_IMAGE,
  DEFAULT_SITE_URL,
  SITE_NAME,
  getSeoForPath,
} from '../../config/seoConfig';
import { useReasoner } from '../../context/ReasonerContext';

function upsertMeta(attrName, attrValue, content) {
  let el = document.head.querySelector(`meta[${attrName}="${attrValue}"]`);
  if (!el) {
    el = document.createElement('meta');
    el.setAttribute(attrName, attrValue);
    document.head.appendChild(el);
  }
  el.setAttribute('content', content);
}

function upsertLink(rel, href, extraAttrs = {}) {
  const selectorParts = [`link[rel="${rel}"]`];
  Object.entries(extraAttrs).forEach(([k, v]) => {
    selectorParts.push(`[${k}="${v}"]`);
  });
  let el = document.head.querySelector(selectorParts.join(''));
  if (!el) {
    el = document.createElement('link');
    el.setAttribute('rel', rel);
    Object.entries(extraAttrs).forEach(([k, v]) => el.setAttribute(k, v));
    document.head.appendChild(el);
  }
  el.setAttribute('href', href);
}

export default function SeoHead({ isNotFound = false }) {
  const { pathname } = useLocation();
  const reasoner = useReasoner();
  const language = reasoner?.language || 'en';

  useEffect(() => {
    const targetPath = isNotFound ? '/404' : pathname;
    const seo = getSeoForPath(targetPath);
    const origin = DEFAULT_SITE_URL.replace(/\/+$/, '');
    const canonicalPath =
      isNotFound ? pathname : targetPath === '/' ? '/' : targetPath;
    const canonicalUrl = `${origin}${canonicalPath}`;
    const imageUrl = `${origin}${DEFAULT_OG_IMAGE}`;

    document.title = seo.title;

    upsertMeta('name', 'description', seo.description);
    upsertMeta('name', 'keywords', seo.keywords);
    upsertMeta('name', 'robots', seo.robots);

    upsertLink('canonical', canonicalUrl);
    upsertLink('alternate', canonicalUrl, { hreflang: 'en' });
    upsertLink('alternate', canonicalUrl, { hreflang: 'ta' });
    upsertLink('alternate', canonicalUrl, { hreflang: 'x-default' });

    upsertMeta('property', 'og:type', seo.ogType);
    upsertMeta('property', 'og:site_name', SITE_NAME);
    upsertMeta('property', 'og:title', seo.title);
    upsertMeta('property', 'og:description', seo.description);
    upsertMeta('property', 'og:url', canonicalUrl);
    upsertMeta('property', 'og:image', imageUrl);
    upsertMeta('property', 'og:image:alt', 'TolNyāya Neuro-Symbolic Reasoner Logo');
    upsertMeta('property', 'og:locale', language === 'ta' ? 'ta_IN' : 'en_US');

    upsertMeta('name', 'twitter:card', 'summary');
    upsertMeta('name', 'twitter:title', seo.title);
    upsertMeta('name', 'twitter:description', seo.description);
    upsertMeta('name', 'twitter:image', imageUrl);
    upsertMeta('name', 'twitter:image:alt', 'TolNyāya Neuro-Symbolic Reasoner Logo');

    const jsonLdPayload = isNotFound
      ? null
      : {
          '@context': 'https://schema.org',
          '@graph': [
            {
              '@type': seo.schemaType || 'WebPage',
              '@id': `${canonicalUrl}#webpage`,
              url: canonicalUrl,
              name: seo.title,
              description: seo.description,
              inLanguage: language === 'ta' ? 'ta' : 'en',
              isPartOf: {
                '@type': 'WebSite',
                '@id': `${origin}/#website`,
                name: SITE_NAME,
                url: `${origin}/`,
              },
            },
            {
              '@type': 'BreadcrumbList',
              itemListElement: (seo.breadcrumbs || []).map((crumb, index) => ({
                '@type': 'ListItem',
                position: index + 1,
                name: crumb.name,
                item: `${origin}${crumb.path}`,
              })),
            },
          ],
        };

    let scriptEl = document.head.querySelector('script[data-seo-jsonld="route"]');
    if (jsonLdPayload) {
      if (!scriptEl) {
        scriptEl = document.createElement('script');
        scriptEl.type = 'application/ld+json';
        scriptEl.setAttribute('data-seo-jsonld', 'route');
        document.head.appendChild(scriptEl);
      }
      scriptEl.textContent = JSON.stringify(jsonLdPayload);
    } else if (scriptEl) {
      scriptEl.remove();
    }
  }, [pathname, language, isNotFound]);

  return null;
}
