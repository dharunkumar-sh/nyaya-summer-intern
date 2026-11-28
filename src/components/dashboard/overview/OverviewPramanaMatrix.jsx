import { useState, useMemo } from "react";
import {
  Scale,
  Eye,
  Cpu,
  GitCompare,
  BookMarked,
  CheckCircle2,
  BookOpen,
} from "lucide-react";
import Card from "../../common/Card";
import Badge from "../../common/Badge";
import { useReasoner } from "../../../context/ReasonerContext";

const PRAMANA_SYSTEM = [
  {
    id: "anumana",
    name: "Anumāna",
    tamilName: "கருதல்",
    sanskritRole: "Inferential Syllogism",
    tamilDescription: "ஐந்துறுப்புப் பஞ்சாவயவ நியாய அனுமானம்",
    weight: 45,
    color: "amber",
    icon: Cpu,
    status: "Primary Active Engine",
    badgeVariant: "orange",
    barColor: "bg-amber-500",
    iconBg: "bg-amber-100 text-amber-800 border-amber-200",
    selectedRing: "ring-amber-500/40 border-amber-500 bg-amber-50/40",
    description:
      "Deductive formal syllogism moving from the observed ecological marker (Lingam) to the unobserved psychological state (Sādhya) via invariant concomitance (Vyāpti).",
    canonicalGround: "Nyāya Sūtra 1.1.5 + Tolkāppiyam Poruḷatikāram Semiotics",
    operationalRole:
      "Synthesizes the 5-step Pañcāvayava deduction & formal theorem proving.",
  },
  {
    id: "pratyaksa",
    name: "Pratyakṣa",
    tamilName: "காட்சி",
    sanskritRole: "Direct Perception",
    tamilDescription: "நேரடி மூலநூற்பா வாசக ஆய்வு",
    weight: 25,
    color: "emerald",
    icon: Eye,
    status: "Direct Grounding",
    badgeVariant: "green",
    barColor: "bg-emerald-500",
    iconBg: "bg-emerald-100 text-emerald-800 border-emerald-200",
    selectedRing: "ring-emerald-500/40 border-emerald-500 bg-emerald-50/40",
    description:
      "Direct textual perception of canonical sūtra tokens, orthography, and morphosyntactic structures in the original classical Tamil text.",
    canonicalGround: "Tolkāppiyam (1,610 Sūtras across 3 Books)",
    operationalRole:
      "Cross-attention semantic retrieval and citation ground verification via Tamil-BERT.",
  },
  {
    id: "sabda",
    name: "Śabda",
    tamilName: "ஆகமம் / உரை",
    sanskritRole: "Verbal Testimony & Authority",
    tamilDescription: "தொல்காப்பியர் மரபும் உரையாசிரியர் நெறியும்",
    weight: 18,
    color: "purple",
    icon: BookMarked,
    status: "Axiomatic Ground",
    badgeVariant: "purple",
    barColor: "bg-purple-600",
    iconBg: "bg-purple-100 text-purple-800 border-purple-200",
    selectedRing: "ring-purple-500/40 border-purple-500 bg-purple-50/40",
    description:
      "Incontestable authority of master grammarian Tolkāppiyar and scholastic traditions of ancient commentators (Iḷampūraṇar, Naccinarkkiniyar, Pērāciriyar).",
    canonicalGround: "Marapiyal, Poruḷiyal & Classical Commentaries",
    operationalRole:
      "Establishes inviolable grammar rules, literary conventions (Valakku & Ceyyuḷ).",
  },
  {
    id: "upamana",
    name: "Upamāna",
    tamilName: "உவமம்",
    sanskritRole: "Analogical Cognition",
    tamilDescription: "திணை உவமவியல் மற்றும் உள்ளுறை இறைச்சி",
    weight: 12,
    color: "blue",
    icon: GitCompare,
    status: "Analogical Mapping",
    badgeVariant: "blue",
    barColor: "bg-blue-500",
    iconBg: "bg-blue-100 text-blue-800 border-blue-200",
    selectedRing: "ring-blue-500/40 border-blue-500 bg-blue-50/40",
    description:
      "Recognition of structural similarity between the natural environment and interior human experience through explicit similes (Uvamam) and implicit eco-metaphors (Uḷḷuṟai / Iraicci).",
    canonicalGround: "Tolkāppiyam Poruḷatikāram (Uvamaviyal 272–310)",
    operationalRole:
      "Enables cross-domain semantic transfer between ecological tokens and affective moods.",
  },
];

export default function OverviewPramanaMatrix() {
  const [selectedPramanaId, setSelectedPramanaId] = useState("anumana");
  const { dashboardSummary } = useReasoner();

  const backendWeights = dashboardSummary?.reasoning_and_soundness?.epistemic_pramana_weights;
  const anumanaWeight = backendWeights?.anumana ?? 45;
  const pratyaksaWeight = backendWeights?.pratyaksa ?? 25;
  const sabdaWeight = backendWeights?.sabda ?? 18;
  const upamanaWeight = backendWeights?.upamana ?? 12;

  const pramanas = useMemo(() => {
    return PRAMANA_SYSTEM.map((p) => {
      let w = p.weight;
      if (p.id === 'anumana') w = anumanaWeight;
      else if (p.id === 'pratyaksa') w = pratyaksaWeight;
      else if (p.id === 'sabda') w = sabdaWeight;
      else if (p.id === 'upamana') w = upamanaWeight;
      return { ...p, weight: w };
    });
  }, [anumanaWeight, pratyaksaWeight, sabdaWeight, upamanaWeight]);

  const activePramana =
    pramanas.find((p) => p.id === selectedPramanaId) || pramanas[0];

  return (
    <Card
      title="Nyāya Pramāṇa Epistemic Instruments"
      subtitle="The 4 Valid Means of Knowledge Cognition in Neuro-Symbolic Tolkāppiyam Reasoning"
      icon={Scale}
      accent="orange"
    >
      <div className="space-y-4">
        {/* Compact Epistemic Weight Distribution Bar */}
        <div className="px-3.5 py-2.5 bg-slate-50/80 rounded-xl border border-slate-200/80 space-y-2">
          <div className="flex flex-wrap items-center justify-between gap-2 text-xs">
            <span className="font-semibold text-slate-700">
              Epistemic Weight Distribution
            </span>
            <span className="font-mono text-[11px] text-emerald-700 font-semibold flex items-center gap-1">
              <CheckCircle2 className="w-3.5 h-3.5 text-emerald-600" />
              100% Validated Grounding
            </span>
          </div>

          <div className="w-full h-2.5 rounded-full overflow-hidden flex bg-slate-200">
            <div
              className="bg-amber-500 h-full transition-all duration-300"
              style={{ width: `${anumanaWeight}%` }}
              title={`Anumāna (Inferential): ${anumanaWeight}%`}
            />
            <div
              className="bg-emerald-500 h-full transition-all duration-300"
              style={{ width: `${pratyaksaWeight}%` }}
              title={`Pratyakṣa (Direct Perception): ${pratyaksaWeight}%`}
            />
            <div
              className="bg-purple-600 h-full transition-all duration-300"
              style={{ width: `${sabdaWeight}%` }}
              title={`Śabda (Canonical Authority): ${sabdaWeight}%`}
            />
            <div
              className="bg-blue-500 h-full transition-all duration-300"
              style={{ width: `${upamanaWeight}%` }}
              title={`Upamāna (Analogical): ${upamanaWeight}%`}
            />
          </div>
        </div>

        {/* Compact 4 Pramāṇa Selector Cards */}
        <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-2.5">
          {pramanas.map((pramana) => {
            const IconComp = pramana.icon;
            const isSelected = selectedPramanaId === pramana.id;

            return (
              <button
                key={pramana.id}
                type="button"
                onClick={() => setSelectedPramanaId(pramana.id)}
                className={`p-3 rounded-xl border text-left transition-all duration-150 cursor-pointer flex items-center gap-3 ${
                  isSelected
                    ? `${pramana.selectedRing} ring-1 shadow-xs`
                    : "bg-white border-slate-200/90 hover:bg-slate-50 hover:border-slate-300"
                }`}
              >
                <div className={`p-2 rounded-lg border shrink-0 ${pramana.iconBg}`}>
                  <IconComp className="w-4 h-4" />
                </div>
                <div className="min-w-0 flex-1">
                  <div className="flex items-center justify-between gap-1.5">
                    <span className="text-sm font-bold text-slate-900 truncate">
                      {pramana.name}
                    </span>
                    <span className="font-mono text-xs font-bold text-slate-700 shrink-0">
                      {pramana.weight}%
                    </span>
                  </div>
                  <div className="text-[11px] font-medium text-purple-700 truncate">
                    {pramana.sanskritRole}
                  </div>
                </div>
              </button>
            );
          })}
        </div>

        {/* Compact Selected Pramāṇa Inspection Panel */}
        {activePramana && (
          <div className="p-4 rounded-xl bg-slate-50 border border-slate-200 space-y-3 animate-in fade-in duration-150">
            <div className="flex flex-wrap items-center justify-between gap-2 pb-2.5 border-b border-slate-200/80">
              <div className="flex items-center gap-2.5">
                <span className="px-2 py-0.5 rounded-md bg-amber-100 border border-amber-200 text-amber-800 font-bold font-mono text-xs">
                  {activePramana.weight}%
                </span>
                <h4 className="text-sm sm:text-base font-bold text-slate-900 font-serif">
                  {activePramana.name} — {activePramana.sanskritRole}
                </h4>
              </div>
              <Badge variant={activePramana.badgeVariant} size="xs">
                {activePramana.status}
              </Badge>
            </div>

            <p className="text-xs sm:text-sm text-slate-700 leading-relaxed">
              {activePramana.description}
            </p>

            <div className="grid grid-cols-1 md:grid-cols-2 gap-2.5 text-xs">
              <div className="p-3 rounded-lg bg-white border border-slate-200/80 space-y-1">
                <div className="flex items-center gap-1.5 text-slate-900 font-semibold">
                  <BookOpen className="w-3.5 h-3.5 text-purple-600" />
                  <span>Classical Textual Ground</span>
                </div>
                <p className="text-slate-600 leading-relaxed">
                  {activePramana.canonicalGround}
                </p>
              </div>

              <div className="p-3 rounded-lg bg-white border border-slate-200/80 space-y-1">
                <div className="flex items-center gap-1.5 text-slate-900 font-semibold">
                  <Cpu className="w-3.5 h-3.5 text-amber-600" />
                  <span>Operational Reasoner Function</span>
                </div>
                <p className="text-slate-600 leading-relaxed">
                  {activePramana.operationalRole}
                </p>
              </div>
            </div>
          </div>
        )}
      </div>
    </Card>
  );
}
