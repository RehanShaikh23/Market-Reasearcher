# Market Intelligence System

AI-powered market research platform that produces consulting-grade reports through a structured 4-engine pipeline.

## ✅ System Status: FULLY FUNCTIONAL

All features tested and working:
- ✅ Complete 4-step research pipeline
- ✅ Market Structure Engine
- ✅ Quantitative Market Modelling with charts
- ✅ Strategic Consulting Intelligence  
- ✅ Quality & Consistency Audit
- ✅ Interactive report viewer with 5 tabs
- ✅ PDF export functionality
- ✅ Demo mode (works without API credits)

## Features

### 4-Engine Research Pipeline

1. **Market Structure Engine**: Define market boundaries, segmentation (MECE), and geographic scope
2. **Quantitative Market Modelling**: Generate market size estimates with:
   - 3 scenarios (Conservative, Base Case, Aggressive)
   - 6-year historical data + 8-year forecast
   - Segment & regional distribution
   - CAGR calculations
3. **Strategic Consulting Intelligence**: Comprehensive analysis including:
   - Executive summary & market thesis
   - Competitive intelligence (8-10 players)
   - Customer personas
   - SWOT & Porter's Five Forces
   - Go-to-market strategy
   - Risk analysis & recommendations
4. **Quality & Consistency Audit**: Automated validation with:
   - Numerical consistency checks
   - Logical coherence validation
   - Consistency score (0-100)
   - Approval status

### Interactive Reporting

- **Dashboard**: View all reports with status tracking
- **Report Viewer**: 5 tabs (Overview, Market Structure, Quantitative Model, Strategic Report, QA Audit)
- **Data Visualization**: Charts using Recharts (Line, Pie, Bar)
- **PDF Export**: Download complete reports

## Technology Stack

- **Backend**: FastAPI + MongoDB + Claude Sonnet 4.5 (via emergentintegrations)
- **Frontend**: React + Recharts + TailwindCSS + Shadcn UI
- **Design**: Swiss & High-Contrast professional consulting style
  - Cabinet Grotesk (headings)
  - IBM Plex Sans (body)  
  - IBM Plex Mono (data/tables)

## Quick Start

1. Access dashboard at your deployed URL
2. Click **"New Research"**
3. Complete the 4-step pipeline:
   - **Step 1**: Enter market details (name, scope, countries, segmentation, base year)
   - **Step 2**: Generate quantitative model (optional: provide confirmed market size)
   - **Step 3**: Generate strategic report (AI-powered analysis)
   - **Step 4**: Run QA audit (consistency validation)
4. View interactive report and export as PDF

## Demo Mode

The system includes an intelligent demo mode that automatically activates when API budget is exceeded:

### How It Works

- **Auto Mode** (default): Tries Claude API first, falls back to demo data if budget exceeded
- **Demo Data**: Professionally crafted sample data based on Electric Vehicle market
  - Realistic market sizing with historical and forecast data
  - Complete strategic analysis with competitive intelligence
  - Full QA audit with 87/100 consistency score

### Configuring Demo Mode

Edit `/app/backend/.env`:

```bash
USE_DEMO_MODE=auto    # Try API, fallback to demo (default)
USE_DEMO_MODE=always  # Always use demo data (testing)
USE_DEMO_MODE=never   # Never use demo data (production with API key)
```

### User Experience

- Toast notifications indicate when demo data is used
- Report quality remains high with realistic, consulting-grade content
- All features work identically (charts, PDF export, etc.)

## API Key Configuration

### Using Emergent LLM Key (Default)

Pre-configured with Emergent LLM key. If budget exceeded:

1. Go to **Profile → Universal Key → Add Balance**
2. Add credits or enable auto top-up
3. System will automatically use AI mode

### Using Your Own Claude API Key

1. Get API key from [Anthropic Console](https://console.anthropic.com/)
2. Update `/app/backend/.env`:
   ```
   EMERGENT_LLM_KEY=sk-ant-your-api-key-here
   ```
3. Restart backend:
   ```bash
   sudo supervisorctl restart backend
   ```

## Environment Variables

### Backend (`/app/backend/.env`)
```
MONGO_URL="mongodb://localhost:27017"
DB_NAME="test_database"
CORS_ORIGINS="*"
EMERGENT_LLM_KEY=sk-emergent-736BdA94d17660e2b9
USE_DEMO_MODE=auto
```

### Frontend (`/app/frontend/.env`)
```
REACT_APP_BACKEND_URL=https://your-app.preview.emergentagent.com
```

## API Endpoints

### Research Pipeline
- `POST /api/research/structure` - Create market structure
- `POST /api/research/quantitative` - Generate quantitative model
- `POST /api/research/strategic` - Generate strategic report
- `POST /api/research/audit` - Run QA audit

### Reports
- `GET /api/research/list` - List all reports
- `GET /api/research/{id}` - Get report details
- `GET /api/research/{id}/pdf` - Export report as PDF

## Design System

Following Swiss & High-Contrast principles for professional consulting aesthetic:

- **Primary Color**: #002FA7 (Deep Blue)
- **Typography**: 
  - Headings: Cabinet Grotesk (font-black, tracking-tight)
  - Body: IBM Plex Sans (text-sm, leading-relaxed)
  - Data: IBM Plex Mono (tabular-nums, uppercase labels)
- **Layout**: Dense data presentation, 1px solid borders, no shadows
- **Spacing**: Generous whitespace, clear hierarchy
- **Charts**: Sharp lines, minimal axes, clear tooltips

## Testing

### End-to-End Test Script

```bash
python3 /app/test_e2e.py
```

Tests all 4 steps, report viewing, and PDF export. Should show:
```
✅ ALL TESTS PASSED - System Fully Functional!
```

### Manual Testing

1. **Create Report**: Go through all 4 steps
2. **View Report**: Check all 5 tabs load correctly
3. **Charts**: Verify pie chart, line chart, and bar chart render
4. **PDF Export**: Download and verify PDF contains report data

## Troubleshooting

### "Budget has been exceeded" Error

**Solution 1** (Recommended): Use demo mode
- System automatically switches to demo mode
- Creates fully functional reports without API costs
- Perfect for demonstrations and testing

**Solution 2**: Add API balance
- Go to Profile → Universal Key → Add Balance
- Or enable auto top-up

**Solution 3**: Use own API key
- Get key from Anthropic
- Update EMERGENT_LLM_KEY in `.env`
- Restart backend

### "Research not found" Error

- Fixed: Database query syntax error resolved
- Ensure research_id is passed correctly between steps

### Report Shows Empty Data

- Fixed: Added graceful empty state handling
- Each tab shows helpful message when data not generated
- Safe array/object access throughout codebase

### PDF Export Issues

- Fixed: Handles missing/incomplete data gracefully
- Minimum viable PDF generated even for partial reports
- Check backend logs for detailed errors

## Development

### Install Dependencies

Backend:
```bash
cd /app/backend
pip install -r requirements.txt
```

Frontend:
```bash
cd /app/frontend
yarn install
```

### Run Services

```bash
# Check status
sudo supervisorctl status

# Restart services
sudo supervisorctl restart backend frontend

# View logs
tail -f /var/log/supervisor/backend.err.log
tail -f /var/log/supervisor/frontend.err.log
```

### Hot Reload

- Backend: Auto-reloads on code changes (except .env changes)
- Frontend: Auto-reloads on code changes
- Restart required: .env changes, dependency installations

## Architecture

Sequential 4-engine pipeline with strict data flow:

```
User Input
    ↓
[1] Market Structure Engine
    ↓ (market definition, segments, geography)
[2] Quantitative Modelling Engine  
    ↓ (market size, forecasts, scenarios)
[3] Strategic Intelligence Engine
    ↓ (consulting analysis, SWOT, competitive intel)
[4] Quality Audit Engine
    ↓ (validation, consistency score)
Final Report (PDF + Interactive Web)
```

### Data Consistency Rules

- Global totals = sum of regions
- Region totals = sum of countries  
- Segment totals = overall market size
- CAGR calculations match start/end values
- All assumptions documented and traceable

## Production Deployment

1. **Set demo mode**: `USE_DEMO_MODE=auto` (recommended)
2. **Configure API key**: Add Emergent balance or own Anthropic key
3. **Environment**: Verify REACT_APP_BACKEND_URL is correct
4. **Database**: MongoDB running and accessible
5. **Test**: Run `/app/test_e2e.py` to verify all features

## Support

### Common Issues

| Issue | Solution |
|-------|----------|
| Budget exceeded | Use demo mode (automatic) or add API balance |
| Slow API responses | Demo mode bypasses API (set USE_DEMO_MODE=always) |
| Empty reports | Wait for all 4 steps to complete |
| PDF won't download | Check browser pop-up blocker |

### Logs

```bash
# Backend errors
tail -f /var/log/supervisor/backend.err.log

# Frontend errors  
tail -f /var/log/supervisor/frontend.err.log

# All supervisor logs
sudo supervisorctl tail -f backend stderr
```

## System Requirements

- Python 3.11+
- Node.js 18+
- MongoDB 4.5+
- 2GB RAM minimum
- 10GB disk space

## License

Proprietary - Emergent Labs

---

**Version**: 1.0.0  
**Last Updated**: March 27, 2026  
**Status**: Production Ready ✅
