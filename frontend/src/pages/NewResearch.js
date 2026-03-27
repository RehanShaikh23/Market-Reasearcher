import { useState } from 'react';
import { useNavigate } from 'react-router-dom';
import axios from 'axios';
import { ArrowLeft, ArrowRight, Check } from '@phosphor-icons/react';
import { toast } from 'sonner';
import BudgetInfoBanner from '@/components/BudgetInfoBanner';
import ProcessingIndicator from '@/components/ProcessingIndicator';

const BACKEND_URL = process.env.REACT_APP_BACKEND_URL;
const API = `${BACKEND_URL}/api`;

const NewResearch = () => {
  const navigate = useNavigate();
  const [currentStep, setCurrentStep] = useState(1);
  const [loading, setLoading] = useState(false);
  const [researchId, setResearchId] = useState(null);
  const [showBanner, setShowBanner] = useState(true);
  const [processingTime, setProcessingTime] = useState(0);
  const [estimatedTime, setEstimatedTime] = useState(0);

  // Time estimates for each step (in seconds)
  const timeEstimates = {
    1: 15, // Market Structure: 15 seconds
    2: 25, // Quantitative Model: 25 seconds
    3: 30, // Strategic Report: 30 seconds
    4: 20  // QA Audit: 20 seconds
  };

  // Form data for each step
  const [structureData, setStructureData] = useState({
    market_name: '',
    scope: 'Global',
    countries: [],
    segmentation: '',
    base_year: new Date().getFullYear(),
    currency: 'USD',
    calculate_tam_sam_som: false
  });

  const [quantData, setQuantData] = useState({
    confirmed_market_size: null,
    scenario: 'base_case'
  });

  const steps = [
    { num: 1, name: 'Market Structure', desc: 'Define market boundaries' },
    { num: 2, name: 'Quantitative Model', desc: 'Market sizing & forecasts' },
    { num: 3, name: 'Strategic Intelligence', desc: 'Consulting-grade analysis' },
    { num: 4, name: 'Quality Audit', desc: 'Consistency validation' }
  ];

  const handleStructureSubmit = async () => {
    if (!structureData.market_name) {
      toast.error('Please enter market name');
      return;
    }

    setLoading(true);
    setEstimatedTime(timeEstimates[1]);
    setProcessingTime(0);

    // Start timer
    const startTime = Date.now();
    const timer = setInterval(() => {
      const elapsed = Math.floor((Date.now() - startTime) / 1000);
      setProcessingTime(elapsed);
    }, 1000);

    try {
      const response = await axios.post(`${API}/research/structure`, {
        ...structureData,
        countries: structureData.countries.length > 0 
          ? structureData.countries 
          : ['United States', 'China', 'European Union']
      });
      
      clearInterval(timer);
      setResearchId(response.data.research_id);
      if (response.data.demo_mode) {
        toast.success('Market structure created (using demo data due to API budget)', { duration: 5000 });
      } else {
        toast.success('Market structure created successfully');
      }
      setCurrentStep(2);
    } catch (error) {
      clearInterval(timer);
      console.error('Error creating structure:', error);
      const errorMsg = error.response?.data?.detail || 'Failed to create market structure';
      
      // Check for budget exceeded error
      if (error.response?.status === 402 || errorMsg.includes('budget') || errorMsg.includes('Budget')) {
        toast.error(errorMsg, { duration: 8000 });
      } else {
        toast.error(errorMsg);
      }
    } finally {
      clearInterval(timer);
      setLoading(false);
      setProcessingTime(0);
    }
  };

  const handleQuantitativeSubmit = async () => {
    setLoading(true);
    setEstimatedTime(timeEstimates[2]);
    setProcessingTime(0);

    const startTime = Date.now();
    const timer = setInterval(() => {
      const elapsed = Math.floor((Date.now() - startTime) / 1000);
      setProcessingTime(elapsed);
    }, 1000);

    try {
      const response = await axios.post(`${API}/research/quantitative`, {
        research_id: researchId,
        ...quantData
      });
      
      clearInterval(timer);
      if (response.data.demo_mode) {
        toast.success('Quantitative model generated (using demo data)', { duration: 5000 });
      } else {
        toast.success('Quantitative model generated');
      }
      setCurrentStep(3);
    } catch (error) {
      clearInterval(timer);
      console.error('Error creating quantitative model:', error);
      toast.error(error.response?.data?.detail || 'Failed to generate quantitative model');
    } finally {
      clearInterval(timer);
      setLoading(false);
      setProcessingTime(0);
    }
  };

  const handleStrategicSubmit = async () => {
    setLoading(true);
    setEstimatedTime(timeEstimates[3]);
    setProcessingTime(0);

    const startTime = Date.now();
    const timer = setInterval(() => {
      const elapsed = Math.floor((Date.now() - startTime) / 1000);
      setProcessingTime(elapsed);
    }, 1000);

    try {
      const response = await axios.post(`${API}/research/strategic`, {
        research_id: researchId
      });
      
      clearInterval(timer);
      if (response.data.demo_mode) {
        toast.success('Strategic report generated (using demo data)', { duration: 5000 });
      } else {
        toast.success('Strategic report generated');
      }
      setCurrentStep(4);
    } catch (error) {
      clearInterval(timer);
      console.error('Error creating strategic report:', error);
      toast.error(error.response?.data?.detail || 'Failed to generate strategic report');
    } finally {
      clearInterval(timer);
      setLoading(false);
      setProcessingTime(0);
    }
  };

  const handleAuditSubmit = async () => {
    setLoading(true);
    setEstimatedTime(timeEstimates[4]);
    setProcessingTime(0);

    const startTime = Date.now();
    const timer = setInterval(() => {
      const elapsed = Math.floor((Date.now() - startTime) / 1000);
      setProcessingTime(elapsed);
    }, 1000);

    try {
      const response = await axios.post(`${API}/research/audit`, {
        research_id: researchId
      });
      
      clearInterval(timer);
      if (response.data.demo_mode) {
        toast.success('Quality audit completed (using demo data)', { duration: 5000 });
      } else {
        toast.success('Quality audit completed');
      }
      setTimeout(() => {
        navigate(`/report/${researchId}`);
      }, 1000);
    } catch (error) {
      clearInterval(timer);
      console.error('Error creating audit:', error);
      toast.error(error.response?.data?.detail || 'Failed to complete audit');
    } finally {
      clearInterval(timer);
      setLoading(false);
      setProcessingTime(0);
    }
  };

  return (
    <div className="min-h-screen bg-white">
      {/* Processing Indicator Overlay */}
      {loading && (
        <ProcessingIndicator 
          estimatedTime={estimatedTime}
          elapsedTime={processingTime}
          stepName={steps[currentStep - 1]?.name || 'Step'}
        />
      )}

      {/* Header */}
      <header className="header border-b border-gray-200 bg-white sticky top-0 z-50">
        <div className="max-w-7xl mx-auto px-6 md:px-8 py-4 flex items-center justify-between">
          <button
            data-testid="back-to-dashboard-btn"
            onClick={() => navigate('/')}
            className="flex items-center gap-2 text-[#4B5563] hover:text-[#0A0A0A] transition-colors"
          >
            <ArrowLeft size={20} />
            <span className="font-medium">Back to Dashboard</span>
          </button>
          <h1 className="text-xl font-bold tracking-tight text-[#0A0A0A]">New Research Project</h1>
        </div>
      </header>

      <main className="max-w-5xl mx-auto px-6 md:px-8 py-8">
        {/* Info Banner */}
        {showBanner && currentStep === 1 && (
          <BudgetInfoBanner onDismiss={() => setShowBanner(false)} />
        )}

        {/* Progress Steps */}
        <div className="mb-8">
          <div className="flex items-center justify-between mb-4">
            {steps.map((step, idx) => (
              <div key={step.num} className="flex items-center">
                <div className="flex flex-col items-center">
                  <div
                    className={`w-10 h-10 rounded-sm border-2 flex items-center justify-center font-bold text-sm transition-colors ${
                      currentStep > step.num
                        ? 'bg-[#002FA7] border-[#002FA7] text-white'
                        : currentStep === step.num
                        ? 'border-[#002FA7] text-[#002FA7]'
                        : 'border-gray-300 text-gray-400'
                    }`}
                  >
                    {currentStep > step.num ? <Check size={20} weight="bold" /> : step.num}
                  </div>
                  <div className="mt-2 text-center">
                    <div className="text-xs font-mono uppercase tracking-wider text-[#4B5563]">{step.name}</div>
                  </div>
                </div>
                {idx < steps.length - 1 && (
                  <div
                    className={`h-0.5 w-16 mx-4 transition-colors ${
                      currentStep > step.num ? 'bg-[#002FA7]' : 'bg-gray-300'
                    }`}
                  />
                )}
              </div>
            ))}
          </div>
        </div>

        {/* Step Content */}
        <div className="card">
          {/* Step 1: Market Structure */}
          {currentStep === 1 && (
            <div data-testid="step-market-structure">
              <h2 className="text-2xl font-bold tracking-tight text-[#0A0A0A] mb-2">Market Structure Engine</h2>
              <p className="text-sm text-[#4B5563] mb-6">Define market boundaries and segmentation</p>

              <div className="space-y-4">
                <div>
                  <label className="data-label block mb-2">Market Name *</label>
                  <input
                    data-testid="market-name-input"
                    type="text"
                    className="input-field w-full"
                    placeholder="e.g., Global Electric Vehicle Market"
                    value={structureData.market_name}
                    onChange={(e) => setStructureData({ ...structureData, market_name: e.target.value })}
                  />
                </div>

                <div className="grid grid-cols-2 gap-4">
                  <div>
                    <label className="data-label block mb-2">Scope</label>
                    <select
                      data-testid="scope-select"
                      className="input-field w-full"
                      value={structureData.scope}
                      onChange={(e) => setStructureData({ ...structureData, scope: e.target.value })}
                    >
                      <option value="Global">Global</option>
                      <option value="Regional">Regional</option>
                      <option value="Country">Country</option>
                    </select>
                  </div>

                  <div>
                    <label className="data-label block mb-2">Base Year</label>
                    <input
                      data-testid="base-year-input"
                      type="number"
                      className="input-field w-full"
                      value={structureData.base_year}
                      onChange={(e) => setStructureData({ ...structureData, base_year: parseInt(e.target.value) })}
                    />
                  </div>
                </div>

                <div>
                  <label className="data-label block mb-2">Countries (comma-separated)</label>
                  <input
                    data-testid="countries-input"
                    type="text"
                    className="input-field w-full"
                    placeholder="United States, China, European Union"
                    onChange={(e) => setStructureData({ ...structureData, countries: e.target.value.split(',').map(c => c.trim()) })}
                  />
                </div>

                <div>
                  <label className="data-label block mb-2">Preferred Segmentation (optional)</label>
                  <input
                    data-testid="segmentation-input"
                    type="text"
                    className="input-field w-full"
                    placeholder="By product type, customer segment, price range..."
                    value={structureData.segmentation}
                    onChange={(e) => setStructureData({ ...structureData, segmentation: e.target.value })}
                  />
                </div>

                <div className="grid grid-cols-2 gap-4">
                  <div>
                    <label className="data-label block mb-2">Currency</label>
                    <select
                      data-testid="currency-select"
                      className="input-field w-full"
                      value={structureData.currency}
                      onChange={(e) => setStructureData({ ...structureData, currency: e.target.value })}
                    >
                      <option value="USD">USD</option>
                      <option value="EUR">EUR</option>
                      <option value="GBP">GBP</option>
                      <option value="JPY">JPY</option>
                      <option value="CNY">CNY</option>
                    </select>
                  </div>

                  <div className="flex items-end">
                    <label className="flex items-center gap-2 cursor-pointer">
                      <input
                        data-testid="tam-sam-som-checkbox"
                        type="checkbox"
                        className="w-4 h-4"
                        checked={structureData.calculate_tam_sam_som}
                        onChange={(e) => setStructureData({ ...structureData, calculate_tam_sam_som: e.target.checked })}
                      />
                      <span className="text-sm text-[#0A0A0A]">Calculate TAM/SAM/SOM</span>
                    </label>
                  </div>
                </div>
              </div>

              <div className="flex justify-end mt-6">
                <button
                  data-testid="structure-submit-btn"
                  onClick={handleStructureSubmit}
                  disabled={loading}
                  className="btn-primary flex items-center gap-2"
                >
                  {loading ? 'Processing...' : 'Generate Structure'}
                  <ArrowRight size={20} weight="bold" />
                </button>
              </div>
            </div>
          )}

          {/* Step 2: Quantitative Model */}
          {currentStep === 2 && (
            <div data-testid="step-quantitative-model">
              <h2 className="text-2xl font-bold tracking-tight text-[#0A0A0A] mb-2">Quantitative Market Modelling</h2>
              <p className="text-sm text-[#4B5563] mb-6">Estimate market size with historical data and forecasts</p>

              <div className="space-y-4">
                <div>
                  <label className="data-label block mb-2">Confirmed Market Size (optional)</label>
                  <input
                    data-testid="market-size-input"
                    type="number"
                    className="input-field w-full"
                    placeholder="Leave empty for AI estimation"
                    onChange={(e) => setQuantData({ ...quantData, confirmed_market_size: e.target.value ? parseFloat(e.target.value) : null })}
                  />
                  <p className="text-xs text-[#9CA3AF] mt-1">If left empty, AI will estimate using three methods</p>
                </div>

                <div>
                  <label className="data-label block mb-2">Scenario</label>
                  <select
                    data-testid="scenario-select"
                    className="input-field w-full"
                    value={quantData.scenario}
                    onChange={(e) => setQuantData({ ...quantData, scenario: e.target.value })}
                  >
                    <option value="conservative">Conservative</option>
                    <option value="base_case">Base Case</option>
                    <option value="aggressive">Aggressive</option>
                  </select>
                </div>
              </div>

              <div className="flex justify-between mt-6">
                <button
                  data-testid="quant-back-btn"
                  onClick={() => setCurrentStep(1)}
                  className="btn-secondary flex items-center gap-2"
                >
                  <ArrowLeft size={20} />
                  Back
                </button>
                <button
                  data-testid="quant-submit-btn"
                  onClick={handleQuantitativeSubmit}
                  disabled={loading}
                  className="btn-primary flex items-center gap-2"
                >
                  {loading ? 'Generating Model...' : 'Generate Quantitative Model'}
                  <ArrowRight size={20} weight="bold" />
                </button>
              </div>
            </div>
          )}

          {/* Step 3: Strategic Report */}
          {currentStep === 3 && (
            <div data-testid="step-strategic-report">
              <h2 className="text-2xl font-bold tracking-tight text-[#0A0A0A] mb-2">Strategic Consulting Intelligence</h2>
              <p className="text-sm text-[#4B5563] mb-6">Generate consulting-grade strategic analysis</p>

              <div className="bg-[#F9FAFB] border border-gray-200 rounded-sm p-4 mb-6">
                <p className="text-sm text-[#4B5563]">
                  This engine will generate a comprehensive strategic report including:
                </p>
                <ul className="mt-3 space-y-1 text-sm text-[#4B5563] list-disc list-inside">
                  <li>Executive Summary & Market Thesis</li>
                  <li>Competitive Intelligence (8-10 players)</li>
                  <li>Customer Personas with Revenue Potential</li>
                  <li>SWOT & Porter's Five Forces Analysis</li>
                  <li>Go-to-Market & Pricing Strategy</li>
                  <li>Risk Analysis & Strategic Recommendations</li>
                </ul>
              </div>

              <div className="flex justify-between mt-6">
                <button
                  data-testid="strategic-back-btn"
                  onClick={() => setCurrentStep(2)}
                  className="btn-secondary flex items-center gap-2"
                >
                  <ArrowLeft size={20} />
                  Back
                </button>
                <button
                  data-testid="strategic-submit-btn"
                  onClick={handleStrategicSubmit}
                  disabled={loading}
                  className="btn-primary flex items-center gap-2"
                >
                  {loading ? 'Generating Report...' : 'Generate Strategic Report'}
                  <ArrowRight size={20} weight="bold" />
                </button>
              </div>
            </div>
          )}

          {/* Step 4: QA Audit */}
          {currentStep === 4 && (
            <div data-testid="step-qa-audit">
              <h2 className="text-2xl font-bold tracking-tight text-[#0A0A0A] mb-2">Quality & Consistency Audit</h2>
              <p className="text-sm text-[#4B5563] mb-6">Validate numerical consistency and logical coherence</p>

              <div className="bg-[#F9FAFB] border border-gray-200 rounded-sm p-4 mb-6">
                <p className="text-sm text-[#4B5563]">
                  The QA engine will verify:
                </p>
                <ul className="mt-3 space-y-1 text-sm text-[#4B5563] list-disc list-inside">
                  <li>Numerical consistency (segments & regions sum correctly)</li>
                  <li>CAGR mathematical accuracy</li>
                  <li>Logical alignment between data and narrative</li>
                  <li>Assumption realism checks</li>
                  <li>Overall consistency score (0-100)</li>
                </ul>
              </div>

              <div className="flex justify-between mt-6">
                <button
                  data-testid="audit-back-btn"
                  onClick={() => setCurrentStep(3)}
                  className="btn-secondary flex items-center gap-2"
                >
                  <ArrowLeft size={20} />
                  Back
                </button>
                <button
                  data-testid="audit-submit-btn"
                  onClick={handleAuditSubmit}
                  disabled={loading}
                  className="btn-primary flex items-center gap-2"
                >
                  {loading ? 'Running Audit...' : 'Complete Quality Audit'}
                  <Check size={20} weight="bold" />
                </button>
              </div>
            </div>
          )}
        </div>
      </main>
    </div>
  );
};

export default NewResearch;