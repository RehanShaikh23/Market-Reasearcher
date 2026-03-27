import { useEffect, useState } from 'react';
import { useParams, useNavigate } from 'react-router-dom';
import axios from 'axios';
import { ArrowLeft, DownloadSimple, ChartLine, CheckCircle, Warning } from '@phosphor-icons/react';
import { toast } from 'sonner';
import { LineChart, Line, BarChart, Bar, PieChart, Pie, Cell, XAxis, YAxis, CartesianGrid, Tooltip, Legend, ResponsiveContainer } from 'recharts';
import jsPDF from 'jspdf';

const BACKEND_URL = process.env.REACT_APP_BACKEND_URL;
const API = `${BACKEND_URL}/api`;

const ViewReport = () => {
  const { id } = useParams();
  const navigate = useNavigate();
  const [report, setReport] = useState(null);
  const [loading, setLoading] = useState(true);
  const [activeTab, setActiveTab] = useState('overview');

  useEffect(() => {
    fetchReport();
  }, [id]);

  const fetchReport = async () => {
    try {
      const response = await axios.get(`${API}/research/${id}`);
      setReport(response.data);
    } catch (error) {
      console.error('Error fetching report:', error);
      toast.error('Failed to load report');
    } finally {
      setLoading(false);
    }
  };

  const handlePDFExport = async () => {
    try {
      const downloadUrl = `${API}/research/${id}/pdf`;
      
      // Try using fetch with blob for better compatibility
      const response = await fetch(downloadUrl);
      const blob = await response.blob();
      
      // Create blob URL
      const blobUrl = window.URL.createObjectURL(blob);
      
      // Create download link
      const link = document.createElement('a');
      link.href = blobUrl;
      link.download = `market_research_${id}.pdf`;
      link.style.display = 'none';
      
      // Append to body, click, and remove
      document.body.appendChild(link);
      link.click();
      
      // Cleanup
      setTimeout(() => {
        document.body.removeChild(link);
        window.URL.revokeObjectURL(blobUrl);
      }, 100);
      
      toast.success('PDF download started - check your downloads folder');
    } catch (error) {
      console.error('Error downloading PDF:', error);
      
      // Fallback: Open in new tab
      try {
        window.open(`${API}/research/${id}/pdf`, '_blank');
        toast.info('PDF opened in new tab - use browser Save As to download');
      } catch (fallbackError) {
        toast.error('Failed to download PDF. Please try again.');
      }
    }
  };

  if (loading) {
    return (
      <div className="min-h-screen bg-white flex items-center justify-center">
        <div className="animate-spin rounded-full h-12 w-12 border-b-2 border-[#002FA7]"></div>
      </div>
    );
  }

  if (!report) {
    return (
      <div className="min-h-screen bg-white flex items-center justify-center">
        <div className="text-center">
          <p className="text-[#4B5563] mb-4">Report not found</p>
          <button onClick={() => navigate('/')} className="btn-primary">
            Back to Dashboard
          </button>
        </div>
      </div>
    );
  }

  const marketStructure = report.market_structure || {};
  const quantModel = report.quantitative_model || {};
  const strategicReport = report.strategic_report || {};
  const qaAudit = report.qa_audit || {};

  const CHART_COLORS = ['#002FA7', '#0A0A0A', '#4B5563', '#9CA3AF', '#059669', '#DC2626'];

  // Prepare chart data - with safety checks
  const historicalForecastData = [
    ...(Array.isArray(quantModel.historical_data) ? quantModel.historical_data : []),
    ...(Array.isArray(quantModel.forecast_data) ? quantModel.forecast_data : [])
  ];

  const segmentData = (Array.isArray(quantModel.segment_distribution) ? quantModel.segment_distribution : []).map((seg, idx) => ({
    ...seg,
    color: CHART_COLORS[idx % CHART_COLORS.length]
  }));

  const regionalData = (Array.isArray(quantModel.regional_distribution) ? quantModel.regional_distribution : []).map((reg, idx) => ({
    ...reg,
    color: CHART_COLORS[idx % CHART_COLORS.length]
  }));

  const tabs = [
    { id: 'overview', name: 'Overview' },
    { id: 'structure', name: 'Market Structure' },
    { id: 'quantitative', name: 'Quantitative Model' },
    { id: 'strategic', name: 'Strategic Report' },
    { id: 'audit', name: 'QA Audit' }
  ];

  return (
    <div className="min-h-screen bg-white">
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
          <div className="flex items-center gap-3">
            <a
              href={`${API}/research/${id}/pdf`}
              target="_blank"
              rel="noopener noreferrer"
              className="btn-secondary flex items-center gap-2 text-sm"
            >
              Open PDF
            </a>
            <button
              data-testid="export-pdf-btn"
              onClick={handlePDFExport}
              className="btn-primary flex items-center gap-2"
            >
              <DownloadSimple size={20} weight="bold" />
              Download PDF
            </button>
          </div>
        </div>
      </header>

      <main className="max-w-7xl mx-auto px-6 md:px-8 py-8">
        {/* Report Header */}
        <div className="mb-8">
          <div className="flex items-start justify-between mb-4">
            <div>
              <h1 className="text-4xl sm:text-5xl tracking-tight font-black text-[#0A0A0A] mb-2">
                {marketStructure.market_name}
              </h1>
              <div className="flex items-center gap-4 text-sm text-[#4B5563]">
                <span className="data-label">
                  {marketStructure.scope} | {marketStructure.currency} | Base Year: {marketStructure.base_year}
                </span>
              </div>
            </div>
            <div className={`status-badge ${report.status === 'completed' ? 'text-[#059669] bg-green-50' : 'text-[#D97706] bg-yellow-50'}`}>
              {report.status === 'completed' ? 'Completed' : 'In Progress'}
            </div>
          </div>
        </div>

        {/* Tabs */}
        <div className="border-b border-gray-200 mb-6">
          <div className="flex gap-6">
            {tabs.map((tab) => (
              <button
                key={tab.id}
                data-testid={`tab-${tab.id}`}
                onClick={() => setActiveTab(tab.id)}
                className={`pb-3 text-sm font-medium transition-colors relative ${
                  activeTab === tab.id
                    ? 'text-[#002FA7]'
                    : 'text-[#4B5563] hover:text-[#0A0A0A]'
                }`}
              >
                {tab.name}
                {activeTab === tab.id && (
                  <div className="absolute bottom-0 left-0 right-0 h-0.5 bg-[#002FA7]" />
                )}
              </button>
            ))}
          </div>
        </div>

        {/* Tab Content */}
        <div>
          {/* Overview Tab */}
          {activeTab === 'overview' && (
            <div data-testid="tab-content-overview" className="space-y-6">
              <div className="card">
                <h2 className="text-2xl font-bold tracking-tight text-[#0A0A0A] mb-4">Executive Summary</h2>
                <p className="text-base leading-relaxed text-[#4B5563]">
                  {strategicReport.executive_summary || 'Executive summary will be available once strategic report is generated.'}
                </p>
              </div>

              {quantModel.scenarios && (
                <div className="grid grid-cols-1 md:grid-cols-3 gap-4">
                  {Object.entries(quantModel.scenarios).map(([scenario, data]) => (
                    <div key={scenario} className="card">
                      <div className="data-label mb-2">{scenario.replace('_', ' ').toUpperCase()}</div>
                      <div className="text-3xl font-black text-[#0A0A0A] mb-1 tabular-nums">
                        {data.market_size ? `${marketStructure.currency} ${data.market_size.toLocaleString()}M` : 'N/A'}
                      </div>
                      <div className="text-sm text-[#4B5563]">
                        CAGR: <span className="font-mono font-semibold">{data.cagr || 'N/A'}%</span>
                      </div>
                    </div>
                  ))}
                </div>
              )}

              {historicalForecastData.length > 0 && (
                <div className="card">
                  <h3 className="text-xl font-semibold text-[#0A0A0A] mb-4">Market Size Trend</h3>
                  <ResponsiveContainer width="100%" height={300}>
                    <LineChart data={historicalForecastData}>
                      <CartesianGrid strokeDasharray="3 3" stroke="#E5E7EB" />
                      <XAxis dataKey="year" stroke="#4B5563" style={{ fontSize: '12px' }} />
                      <YAxis stroke="#4B5563" style={{ fontSize: '12px' }} />
                      <Tooltip
                        contentStyle={{
                          backgroundColor: '#FFFFFF',
                          border: '1px solid #E5E7EB',
                          borderRadius: '0.125rem'
                        }}
                      />
                      <Line type="monotone" dataKey="value" stroke="#002FA7" strokeWidth={2} dot={{ fill: '#002FA7' }} />
                    </LineChart>
                  </ResponsiveContainer>
                </div>
              )}
            </div>
          )}

          {/* Market Structure Tab */}
          {activeTab === 'structure' && (
            <div data-testid="tab-content-structure" className="space-y-6">
              <div className="card">
                <h2 className="text-2xl font-bold tracking-tight text-[#0A0A0A] mb-4">Market Definition</h2>
                <p className="text-base leading-relaxed text-[#4B5563]">
                  {marketStructure.market_definition || 'Market definition will be available once structure is generated.'}
                </p>
              </div>

              <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
                <div className="card">
                  <h3 className="text-xl font-semibold text-[#0A0A0A] mb-3">In Scope</h3>
                  <ul className="space-y-2">
                    {(marketStructure.in_scope || []).map((item, idx) => (
                      <li key={idx} className="flex items-start gap-2 text-sm text-[#4B5563]">
                        <CheckCircle size={16} weight="fill" className="text-[#059669] mt-0.5 flex-shrink-0" />
                        <span>{item}</span>
                      </li>
                    ))}
                  </ul>
                </div>

                <div className="card">
                  <h3 className="text-xl font-semibold text-[#0A0A0A] mb-3">Out of Scope</h3>
                  <ul className="space-y-2">
                    {(marketStructure.out_of_scope || []).map((item, idx) => (
                      <li key={idx} className="flex items-start gap-2 text-sm text-[#4B5563]">
                        <Warning size={16} weight="fill" className="text-[#DC2626] mt-0.5 flex-shrink-0" />
                        <span>{item}</span>
                      </li>
                    ))}
                  </ul>
                </div>
              </div>

              {marketStructure.segment_hierarchy && (
                <div className="card">
                  <h3 className="text-xl font-semibold text-[#0A0A0A] mb-3">Segment Hierarchy</h3>
                  <pre className="text-sm bg-[#F9FAFB] p-4 rounded-sm overflow-auto border border-gray-200">
                    {JSON.stringify(marketStructure.segment_hierarchy, null, 2)}
                  </pre>
                </div>
              )}
            </div>
          )}

          {/* Quantitative Model Tab */}
          {activeTab === 'quantitative' && (
            <div data-testid="tab-content-quantitative" className="space-y-6">
              {!quantModel || Object.keys(quantModel).length === 0 ? (
                <div className="card text-center py-12">
                  <p className="text-[#4B5563] mb-2">Quantitative model not yet generated</p>
                  <p className="text-sm text-[#9CA3AF]">Complete the Quantitative Modelling step to see market sizing data</p>
                </div>
              ) : (
                <>
                  {segmentData.length > 0 && (
                <div className="card">
                  <h3 className="text-xl font-semibold text-[#0A0A0A] mb-4">Segment Distribution</h3>
                  <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
                    <ResponsiveContainer width="100%" height={300}>
                      <PieChart>
                        <Pie
                          data={segmentData}
                          dataKey="share_percent"
                          nameKey="segment"
                          cx="50%"
                          cy="50%"
                          outerRadius={100}
                          label
                        >
                          {segmentData.map((entry, index) => (
                            <Cell key={`cell-${index}`} fill={entry.color} />
                          ))}
                        </Pie>
                        <Tooltip />
                      </PieChart>
                    </ResponsiveContainer>
                    <div className="space-y-2">
                      {segmentData.map((seg, idx) => (
                        <div key={idx} className="flex items-center justify-between p-2 border border-gray-200 rounded-sm">
                          <div className="flex items-center gap-2">
                            <div className="w-4 h-4 rounded-sm" style={{ backgroundColor: seg.color }}></div>
                            <span className="text-sm font-medium text-[#0A0A0A]">{seg.segment}</span>
                          </div>
                          <div className="text-right">
                            <div className="text-sm font-mono font-semibold text-[#0A0A0A]">{seg.share_percent}%</div>
                            <div className="text-xs text-[#4B5563]">{seg.value ? `${seg.value.toLocaleString()}M` : ''}</div>
                          </div>
                        </div>
                      ))}
                    </div>
                  </div>
                </div>
              )}

              {regionalData.length > 0 && (
                <div className="card">
                  <h3 className="text-xl font-semibold text-[#0A0A0A] mb-4">Regional Distribution</h3>
                  <ResponsiveContainer width="100%" height={300}>
                    <BarChart data={regionalData}>
                      <CartesianGrid strokeDasharray="3 3" stroke="#E5E7EB" />
                      <XAxis dataKey="region" stroke="#4B5563" style={{ fontSize: '12px' }} />
                      <YAxis stroke="#4B5563" style={{ fontSize: '12px' }} />
                      <Tooltip
                        contentStyle={{
                          backgroundColor: '#FFFFFF',
                          border: '1px solid #E5E7EB',
                          borderRadius: '0.125rem'
                        }}
                      />
                      <Bar dataKey="share_percent" fill="#002FA7" />
                    </BarChart>
                  </ResponsiveContainer>
                </div>
              )}

              {quantModel.assumptions && quantModel.assumptions.length > 0 && (
                <div className="card">
                  <h3 className="text-xl font-semibold text-[#0A0A0A] mb-3">Key Assumptions</h3>
                  <ul className="space-y-2">
                    {quantModel.assumptions.map((assumption, idx) => (
                      <li key={idx} className="text-sm text-[#4B5563] pl-4 border-l-2 border-[#E5E7EB]">
                        {assumption}
                      </li>
                    ))}
                  </ul>
                </div>
              )}
                </>
              )}
            </div>
          )}

          {/* Strategic Report Tab */}
          {activeTab === 'strategic' && (
            <div data-testid="tab-content-strategic" className="space-y-6">
              {!strategicReport || Object.keys(strategicReport).length === 0 ? (
                <div className="card text-center py-12">
                  <p className="text-[#4B5563] mb-2">Strategic report not yet generated</p>
                  <p className="text-sm text-[#9CA3AF]">Complete the Strategic Intelligence step to see comprehensive analysis</p>
                </div>
              ) : (
                <>
                  {strategicReport.market_thesis && (
                <div className="card">
                  <h3 className="text-xl font-semibold text-[#0A0A0A] mb-3">Market Thesis</h3>
                  <p className="text-base leading-relaxed text-[#4B5563]">{strategicReport.market_thesis}</p>
                </div>
              )}

              {strategicReport.competitive_intelligence && strategicReport.competitive_intelligence.length > 0 && (
                <div className="card">
                  <h3 className="text-xl font-semibold text-[#0A0A0A] mb-4">Competitive Intelligence</h3>
                  <div className="space-y-3">
                    {strategicReport.competitive_intelligence.map((comp, idx) => (
                      <div key={idx} className="border border-gray-200 rounded-sm p-4">
                        <div className="font-semibold text-[#0A0A0A] mb-1">{comp.company}</div>
                        <div className="text-sm text-[#4B5563] mb-1">{comp.strategy}</div>
                        <div className="data-label">{comp.position}</div>
                      </div>
                    ))}
                  </div>
                </div>
              )}

              {strategicReport.swot_analysis && (
                <div className="card">
                  <h3 className="text-xl font-semibold text-[#0A0A0A] mb-4">SWOT Analysis</h3>
                  <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
                    <div className="border border-gray-200 rounded-sm p-4">
                      <div className="data-label mb-2 text-[#059669]">Strengths</div>
                      <ul className="space-y-1">
                        {(strategicReport.swot_analysis.strengths || []).map((item, idx) => (
                          <li key={idx} className="text-sm text-[#4B5563]">• {item}</li>
                        ))}
                      </ul>
                    </div>
                    <div className="border border-gray-200 rounded-sm p-4">
                      <div className="data-label mb-2 text-[#DC2626]">Weaknesses</div>
                      <ul className="space-y-1">
                        {(strategicReport.swot_analysis.weaknesses || []).map((item, idx) => (
                          <li key={idx} className="text-sm text-[#4B5563]">• {item}</li>
                        ))}
                      </ul>
                    </div>
                    <div className="border border-gray-200 rounded-sm p-4">
                      <div className="data-label mb-2 text-[#002FA7]">Opportunities</div>
                      <ul className="space-y-1">
                        {(strategicReport.swot_analysis.opportunities || []).map((item, idx) => (
                          <li key={idx} className="text-sm text-[#4B5563]">• {item}</li>
                        ))}
                      </ul>
                    </div>
                    <div className="border border-gray-200 rounded-sm p-4">
                      <div className="data-label mb-2 text-[#D97706]">Threats</div>
                      <ul className="space-y-1">
                        {(strategicReport.swot_analysis.threats || []).map((item, idx) => (
                          <li key={idx} className="text-sm text-[#4B5563]">• {item}</li>
                        ))}
                      </ul>
                    </div>
                  </div>
                </div>
              )}

              {strategicReport.strategic_recommendation && (
                <div className="card bg-[#F9FAFB]">
                  <h3 className="text-xl font-semibold text-[#0A0A0A] mb-3">Strategic Recommendation</h3>
                  <p className="text-base leading-relaxed text-[#4B5563]">{strategicReport.strategic_recommendation}</p>
                </div>
              )}
                </>
              )}
            </div>
          )}

          {/* QA Audit Tab */}
          {activeTab === 'audit' && (
            <div data-testid="tab-content-audit" className="space-y-6">
              {!qaAudit || Object.keys(qaAudit).length === 0 ? (
                <div className="card text-center py-12">
                  <p className="text-[#4B5563] mb-2">QA audit not yet completed</p>
                  <p className="text-sm text-[#9CA3AF]">Complete the Quality Audit step to see validation results</p>
                </div>
              ) : (
                <>
                  {qaAudit.consistency_score !== undefined && (
                <div className="card">
                  <h3 className="text-xl font-semibold text-[#0A0A0A] mb-4">Consistency Score</h3>
                  <div className="flex items-end gap-4">
                    <div className="text-6xl font-black text-[#002FA7] tabular-nums">{qaAudit.consistency_score}</div>
                    <div className="text-2xl text-[#4B5563] mb-2">/100</div>
                  </div>
                  <div className="mt-4 h-2 bg-gray-200 rounded-sm overflow-hidden">
                    <div
                      className="h-full bg-[#002FA7] transition-all"
                      style={{ width: `${qaAudit.consistency_score}%` }}
                    ></div>
                  </div>
                  <div className="mt-2">
                    {qaAudit.approval_status === 'approved' ? (
                      <div className="flex items-center gap-2 text-[#059669]">
                        <CheckCircle size={20} weight="fill" />
                        <span className="font-medium">Report Approved</span>
                      </div>
                    ) : (
                      <div className="flex items-center gap-2 text-[#D97706]">
                        <Warning size={20} weight="fill" />
                        <span className="font-medium">Needs Revision</span>
                      </div>
                    )}
                  </div>
                </div>
              )}

              {qaAudit.issues_found && qaAudit.issues_found.length > 0 && (
                <div className="card">
                  <h3 className="text-xl font-semibold text-[#0A0A0A] mb-4">Issues Found</h3>
                  <div className="space-y-3">
                    {qaAudit.issues_found.map((issue, idx) => (
                      <div
                        key={idx}
                        className={`border rounded-sm p-4 ${
                          issue.severity === 'high'
                            ? 'border-red-200 bg-red-50'
                            : issue.severity === 'medium'
                            ? 'border-yellow-200 bg-yellow-50'
                            : 'border-gray-200 bg-gray-50'
                        }`}
                      >
                        <div className="flex items-center gap-2 mb-2">
                          <span className={`status-badge ${
                            issue.severity === 'high' ? 'text-[#DC2626] bg-red-100' :
                            issue.severity === 'medium' ? 'text-[#D97706] bg-yellow-100' :
                            'text-[#4B5563] bg-gray-100'
                          }`}>
                            {issue.severity}
                          </span>
                          {issue.location && <span className="data-label">{issue.location}</span>}
                        </div>
                        <p className="text-sm text-[#4B5563]">{issue.issue}</p>
                      </div>
                    ))}
                  </div>
                </div>
              )}

              {qaAudit.overall_assessment && (
                <div className="card">
                  <h3 className="text-xl font-semibold text-[#0A0A0A] mb-3">Overall Assessment</h3>
                  <p className="text-base leading-relaxed text-[#4B5563]">{qaAudit.overall_assessment}</p>
                </div>
              )}
                </>
              )}
            </div>
          )}
        </div>
      </main>
    </div>
  );
};

export default ViewReport;
