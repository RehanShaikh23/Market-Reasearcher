import { useEffect, useState } from 'react';
import { useNavigate } from 'react-router-dom';
import axios from 'axios';
import { PlusCircle, FileText, TrendUp } from '@phosphor-icons/react';
import { toast } from 'sonner';

const BACKEND_URL = process.env.REACT_APP_BACKEND_URL;
const API = `${BACKEND_URL}/api`;

const Dashboard = () => {
  const navigate = useNavigate();
  const [reports, setReports] = useState([]);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    fetchReports();
  }, []);

  const fetchReports = async () => {
    try {
      const response = await axios.get(`${API}/research/list`);
      setReports(response.data);
    } catch (error) {
      console.error('Error fetching reports:', error);
      toast.error('Failed to load reports');
    } finally {
      setLoading(false);
    }
  };

  const getStatusLabel = (status) => {
    const labels = {
      structure_pending: 'Structure',
      quantitative_pending: 'Quantitative',
      strategic_pending: 'Strategic',
      audit_pending: 'Audit',
      completed: 'Completed'
    };
    return labels[status] || status;
  };

  const getStatusColor = (status) => {
    if (status === 'completed') return 'text-[#059669] bg-green-50';
    return 'text-[#D97706] bg-yellow-50';
  };

  return (
    <div className="min-h-screen bg-white">
      {/* Header */}
      <header className="header border-b border-gray-200 bg-white sticky top-0 z-50">
        <div className="max-w-7xl mx-auto px-6 md:px-8 py-4 flex items-center justify-between">
          <div className="flex items-center gap-3">
            <TrendUp size={32} weight="bold" className="text-[#002FA7]" />
            <h1 className="text-2xl font-black tracking-tight text-[#0A0A0A]">Market Intelligence System</h1>
          </div>
          <button
            data-testid="new-research-btn"
            onClick={() => navigate('/new')}
            className="btn-primary flex items-center gap-2"
          >
            <PlusCircle size={20} weight="bold" />
            New Research
          </button>
        </div>
      </header>

      {/* Main Content */}
      <main className="max-w-7xl mx-auto px-6 md:px-8 py-8">
        {/* Hero Section */}
        <div className="mb-8 border border-gray-200 rounded-sm p-6 md:p-8 bg-[#F9FAFB]">
          <h2 className="text-4xl sm:text-5xl tracking-tight font-black text-[#0A0A0A] mb-3">
            Consulting-Grade Market Research
          </h2>
          <p className="text-base text-[#4B5563] leading-relaxed max-w-3xl">
            AI-powered research pipeline delivering mathematically consistent, evidence-based market intelligence reports for investors and executives.
          </p>
        </div>

        {/* Reports List */}
        <div>
          <div className="flex items-center justify-between mb-4">
            <h3 className="text-xl font-semibold text-[#0A0A0A]">Research Reports</h3>
            <span className="data-label">{reports.length} Total</span>
          </div>

          {loading ? (
            <div className="text-center py-12">
              <div className="inline-block animate-spin rounded-full h-8 w-8 border-b-2 border-[#002FA7]"></div>
            </div>
          ) : reports.length === 0 ? (
            <div className="card text-center py-12">
              <FileText size={48} className="mx-auto mb-4 text-[#9CA3AF]" />
              <p className="text-[#4B5563] mb-4">No research reports yet</p>
              <button
                data-testid="empty-state-new-btn"
                onClick={() => navigate('/new')}
                className="btn-primary"
              >
                Create First Report
              </button>
            </div>
          ) : (
            <div className="grid gap-4">
              {reports.map((report) => (
                <div
                  key={report.id}
                  data-testid={`report-card-${report.id}`}
                  className="card cursor-pointer"
                  onClick={() => navigate(`/report/${report.id}`)}
                >
                  <div className="flex items-start justify-between">
                    <div className="flex-1">
                      <h4 className="text-lg font-medium text-[#0A0A0A] mb-2">{report.market_name}</h4>
                      <div className="flex items-center gap-4 text-sm text-[#4B5563]">
                        <span className="data-label">
                          {new Date(report.created_at).toLocaleDateString('en-US', {
                            year: 'numeric',
                            month: 'short',
                            day: 'numeric'
                          })}
                        </span>
                        <span className={`status-badge ${getStatusColor(report.status)}`}>
                          {getStatusLabel(report.status)}
                        </span>
                      </div>
                    </div>
                    <FileText size={24} className="text-[#9CA3AF]" />
                  </div>
                </div>
              ))}
            </div>
          )}
        </div>
      </main>
    </div>
  );
};

export default Dashboard;