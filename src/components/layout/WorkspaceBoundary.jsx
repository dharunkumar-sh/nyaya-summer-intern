import { Component, Suspense } from 'react';

/** @extends {Component<{children: import('react').ReactNode}, {failed: boolean}>} */
export default class WorkspaceBoundary extends Component {
  state = { failed: false };

  static getDerivedStateFromError() {
    return { failed: true };
  }

  render() {
    if (this.state.failed) {
      return (
        <div role="alert" className="p-4 text-sm text-slate-700">
          This workspace could not be displayed.{' '}
          <button className="underline" onClick={() => window.location.reload()}>Reload page</button>
        </div>
      );
    }

    return (
      <Suspense fallback={<p role="status" className="p-4 text-sm text-slate-600">Loading workspace…</p>}>
        {this.props.children}
      </Suspense>
    );
  }
}
