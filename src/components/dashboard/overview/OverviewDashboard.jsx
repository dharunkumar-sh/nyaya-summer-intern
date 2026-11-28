import OverviewHeroBanner from './OverviewHeroBanner';
import OverviewKpiGrid from './OverviewKpiGrid';
import OverviewTinaiLandscapeExplorer from './OverviewTinaiLandscapeExplorer';
import OverviewPramanaMatrix from './OverviewPramanaMatrix';
import OverviewModulesQuickNav from './OverviewModulesQuickNav';

export default function OverviewDashboard() {
  return (
    <div className="space-y-6 sm:space-y-8 animate-in fade-in duration-200">
      <OverviewHeroBanner />
      <OverviewKpiGrid />
      <OverviewModulesQuickNav />
      <OverviewTinaiLandscapeExplorer />
      <OverviewPramanaMatrix />
    </div>
  );
}
