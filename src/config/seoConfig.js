export const SITE_NAME = 'TolNyāya';
export const DEFAULT_SITE_URL =
  import.meta.env.VITE_SITE_URL ||
  (typeof window !== 'undefined' ? window.location.origin : 'https://tolnyaya.org');

export const DEFAULT_OG_IMAGE = '/logo.png';

export const SEO_ROUTES = {
  '/': {
    title: 'TolNyāya | Neuro-Symbolic Reasoner for Tolkāppiyam',
    description:
      'Explore Tolkāppiyam with TolNyāya: combining Tamil-BERT semantic search, 5-stage Nyāya syllogistic inference, and knowledge graph reasoning over 1,610 classical sūtras.',
    keywords:
      'Tolkāppiyam, TolNyāya, Neuro-Symbolic AI, Tamil-BERT, Nyāya Logic, Knowledge Graph, Classical Tamil, Tiṇai, Pramāṇa',
    robots: 'index, follow',
    ogType: 'website',
    breadcrumbs: [{ name: 'Overview Dashboard', path: '/' }],
    schemaType: 'WebApplication',
  },
  '/query-center': {
    title: 'Query Center | TolNyāya Neuro-Symbolic Reasoner',
    description:
      'Formulate research questions in English or Tamil and run hybrid vector, BM25, and knowledge graph retrieval with 5-stage Nyāya inference over Tolkāppiyam.',
    keywords:
      'Tolkāppiyam Query Center, Hybrid RAG, Tamil-BERT Search, Nyāya Inference, Classical Tamil QA',
    robots: 'index, follow',
    ogType: 'website',
    breadcrumbs: [
      { name: 'Overview', path: '/' },
      { name: 'Query Center', path: '/query-center' },
    ],
    schemaType: 'WebPage',
  },
  '/query-library': {
    title: 'Research Queries Library | TolNyāya',
    description:
      'Browse curated research inquiries across Tolkāppiyam grammar, Akam love poetics, Puram heroics, culture, and commentary, ready to run in the Query Center.',
    keywords:
      'Tolkāppiyam Query Library, Akam, Puram, Tamil Grammar Questions, Epistemic Queries',
    robots: 'index, follow',
    ogType: 'website',
    breadcrumbs: [
      { name: 'Overview', path: '/' },
      { name: 'Query Library', path: '/query-library' },
    ],
    schemaType: 'CollectionPage',
  },
  '/knowledge-graph': {
    title: 'Knowledge Graph Explorer | TolNyāya',
    description:
      'Interactive D3 SVG knowledge graph visualizing ontological entities, Tiṇai eco-poetic concepts, and semantic relations across Tolkāppiyam.',
    keywords:
      'Tolkāppiyam Knowledge Graph, Tamil Ontology, Neo4j, Semantic Relations, D3 Graph',
    robots: 'index, follow',
    ogType: 'website',
    breadcrumbs: [
      { name: 'Overview', path: '/' },
      { name: 'Knowledge Graph', path: '/knowledge-graph' },
    ],
    schemaType: 'WebPage',
  },
  '/reasoning': {
    title: 'Nyāya 5-Stage Reasoning Trace | TolNyāya',
    description:
      'Inspect the 5-stage Pañcāvayava syllogistic deduction (Pratijñā, Hetu, Udāharaṇa, Upanaya, Nigamana) and formal proof trace for Tolkāppiyam inquiries.',
    keywords:
      'Nyāya Reasoning, Pañcāvayava, Syllogistic Inference, Tolkāppiyam Logic, Formal Proof',
    robots: 'index, follow',
    ogType: 'website',
    breadcrumbs: [
      { name: 'Overview', path: '/' },
      { name: 'Nyāya Reasoning Trace', path: '/reasoning' },
    ],
    schemaType: 'WebPage',
  },
  '/evidence': {
    title: 'Retrieved Canonical Evidence | TolNyāya',
    description:
      'Examine retrieved primary sūtras from Tolkāppiyam with relevance scores, provenance metadata, and epistemic justifications.',
    keywords:
      'Tolkāppiyam Sūtras, Canonical Evidence, Hybrid Retrieval, Provenance',
    robots: 'index, follow',
    ogType: 'website',
    breadcrumbs: [
      { name: 'Overview', path: '/' },
      { name: 'Retrieved Evidence', path: '/evidence' },
    ],
    schemaType: 'WebPage',
  },
  '/analytics': {
    title: 'Analytics & Knowledge Graph Health | TolNyāya',
    description:
      'Review system performance profiles, search strategy comparisons, inference latency, and knowledge graph density metrics for TolNyāya.',
    keywords:
      'TolNyāya Analytics, Knowledge Graph Health, Hybrid Search Benchmark, Inference Latency',
    robots: 'index, follow',
    ogType: 'website',
    breadcrumbs: [
      { name: 'Overview', path: '/' },
      { name: 'Analytics & KG Health', path: '/analytics' },
    ],
    schemaType: 'WebPage',
  },
  '/404': {
    title: '404 Page Not Found | TolNyāya',
    description:
      'The requested TolNyāya workspace page could not be found. Return to the Overview Dashboard or Query Library.',
    keywords: '404, Page Not Found, TolNyāya',
    robots: 'noindex, nofollow',
    ogType: 'website',
    breadcrumbs: [{ name: 'Overview', path: '/' }],
    schemaType: 'WebPage',
  },
};

export function getSeoForPath(pathname) {
  const normalized =
    pathname && pathname.length > 1 ? pathname.replace(/\/+$/, '') : '/';
  return SEO_ROUTES[normalized] || SEO_ROUTES['/404'];
}
