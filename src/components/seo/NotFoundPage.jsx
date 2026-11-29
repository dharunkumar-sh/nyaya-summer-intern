import { Link } from 'react-router-dom';
import { Home, Library, SearchX } from 'lucide-react';
import SeoHead from './SeoHead';

export default function NotFoundPage() {
  return (
    <div className="max-w-xl mx-auto my-12 p-8 rounded-2xl bg-white border border-slate-200 shadow-sm text-center space-y-4">
      <SeoHead isNotFound />
      <div className="w-12 h-12 rounded-xl bg-purple-50 border border-purple-200 text-purple-700 flex items-center justify-center mx-auto">
        <SearchX className="w-6 h-6" aria-hidden="true" />
      </div>
      <h1 className="text-2xl font-extrabold text-slate-900">
        404 — Page Not Found
      </h1>
      <p className="text-sm text-slate-600 leading-relaxed">
        The requested workspace route does not exist. Use one of the links below to return to the TolNyāya dashboard.
      </p>
      <div className="flex flex-wrap items-center justify-center gap-3 pt-2">
        <Link
          to="/"
          className="inline-flex items-center gap-2 px-4 py-2 rounded-lg bg-purple-700 hover:bg-purple-800 text-white text-xs font-semibold transition-colors"
        >
          <Home className="w-3.5 h-3.5" aria-hidden="true" />
          Overview Dashboard
        </Link>
        <Link
          to="/query-library"
          className="inline-flex items-center gap-2 px-4 py-2 rounded-lg border border-slate-200 bg-slate-50 hover:bg-slate-100 text-slate-700 text-xs font-semibold transition-colors"
        >
          <Library className="w-3.5 h-3.5" aria-hidden="true" />
          Query Library
        </Link>
      </div>
    </div>
  );
}
