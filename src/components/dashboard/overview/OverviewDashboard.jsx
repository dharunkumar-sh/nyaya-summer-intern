import OverviewHeroBanner from './OverviewHeroBanner';
import OverviewKpiGrid from './OverviewKpiGrid';
import OverviewTinaiLandscapeExplorer from './OverviewTinaiLandscapeExplorer';
import OverviewPramanaMatrix from './OverviewPramanaMatrix';
// import OverviewHetvabhasaGuard from './OverviewHetvabhasaGuard';
import OverviewModulesQuickNav from './OverviewModulesQuickNav';

export default function OverviewDashboard() {
  return (
    <div className="space-y-6 sm:space-y-8 animate-in fade-in duration-200">
      {/* 1. Hero Executive System Banner */}
      <OverviewHeroBanner />

      {/* 2. Key Epistemic & Architectural KPI Cards */}
      <OverviewKpiGrid />

      {/* 3. Specialized Research Workspace Quick Navigation Hub */}
      <OverviewModulesQuickNav />

      {/* 4. Tolkāppiyam Tiṇai Eco-Poetic System */}
      <OverviewTinaiLandscapeExplorer />

      {/* 5. Nyāya Pramāṇa Epistemic Instruments */}
      <OverviewPramanaMatrix />

      {/* 6. Formal verification has been disabled for the dashboard. */}
      {/* <OverviewHetvabhasaGuard /> */}

      {/* 7. Canonical 3-Atikāram Corpus Architecture */}
    </div>
  );
}
