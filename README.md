# Market Intelligence System

AI-powered market research platform that produces consulting-grade reports through a structured 4-engine pipeline.

## Features

- **Market Structure Engine**: Define market boundaries, segmentation, and geographic scope
- **Quantitative Market Modelling**: Generate market size estimates with historical data and forecasts
- **Strategic Consulting Intelligence**: Comprehensive strategic analysis with SWOT, Porter's Five Forces, and recommendations
- **Quality & Consistency Audit**: Automated validation of numerical consistency and logical coherence

## Technology Stack

- **Backend**: FastAPI + MongoDB + Claude Sonnet 4.5 (via emergentintegrations)
- **Frontend**: React + Recharts + TailwindCSS
- **Design**: Swiss & High-Contrast professional consulting style

## Quick Start

1. Access the dashboard at your deployed URL
2. Click "New Research" to start creating a report
3. Follow the 4-step pipeline:
   - Step 1: Market Structure
   - Step 2: Quantitative Model
   - Step 3: Strategic Report
   - Step 4: QA Audit
4. View and export your completed report as PDF

## API Key Configuration

### Using Emergent LLM Key (Default)

The system comes pre-configured with an Emergent LLM key. If you encounter budget exceeded errors:

1. Go to **Profile → Universal Key → Add Balance**
2. Add credits to continue using the service
3. Enable auto top-up to avoid interruptions

### Using Your Own Claude API Key

To use your own Anthropic Claude API key:

1. Open `/app/backend/.env`
2. Replace the `EMERGENT_LLM_KEY` value with your Anthropic API key:
   ```
   EMERGENT_LLM_KEY=sk-ant-your-api-key-here
   ```
3. Restart the backend:
   ```bash
   sudo supervisorctl restart backend
   ```

## Environment Variables

### Backend (`/app/backend/.env`)
- `MONGO_URL`: MongoDB connection string
- `DB_NAME`: Database name
- `CORS_ORIGINS`: Allowed CORS origins
- `EMERGENT_LLM_KEY`: Claude API key (Emergent or Anthropic)

### Frontend (`/app/frontend/.env`)
- `REACT_APP_BACKEND_URL`: Backend API URL

## API Endpoints

- `POST /api/research/structure` - Create market structure
- `POST /api/research/quantitative` - Generate quantitative model
- `POST /api/research/strategic` - Generate strategic report
- `POST /api/research/audit` - Run QA audit
- `GET /api/research/list` - List all reports
- `GET /api/research/{id}` - Get report details
- `GET /api/research/{id}/pdf` - Export report as PDF

## Design System

Following Swiss & High-Contrast design principles:

- **Typography**: Cabinet Grotesk (headings), IBM Plex Sans (body), IBM Plex Mono (data)
- **Colors**: Primary #002FA7, minimal use of shadows, 1px solid borders
- **Layout**: Dense data presentation, high clarity, professional consulting aesthetic

## Troubleshooting

### Budget Exceeded Error

If you see "Budget has been exceeded":
- **Option 1**: Add balance to your Emergent LLM key (Profile → Universal Key)
- **Option 2**: Use your own Claude API key (see API Key Configuration above)

### 502 Gateway Error

If Claude API returns 502 errors:
- Wait a moment and try again
- The service may be experiencing temporary issues
- Check your API key status

### PDF Export Issues

If PDF export fails:
- Ensure all 4 steps of the pipeline are completed
- Check that the research status is "completed"
- View backend logs for detailed error messages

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

Services are managed by supervisor:
```bash
sudo supervisorctl status
sudo supervisorctl restart backend
sudo supervisorctl restart frontend
```

### View Logs

```bash
tail -f /var/log/supervisor/backend.err.log
tail -f /var/log/supervisor/frontend.err.log
```

## Architecture

The system follows a strict sequential pipeline architecture:

1. **User Input** → Market parameters
2. **Structure Engine** → Market definition & segmentation
3. **Quantitative Engine** → Market sizing with scenarios
4. **Strategic Engine** → Consulting-grade analysis
5. **Audit Engine** → Quality validation
6. **Output** → Interactive web report + PDF export

All numerical data flows logically through the pipeline, ensuring mathematical consistency and traceability of assumptions.

## Support

For issues or questions:
- Check backend logs: `/var/log/supervisor/backend.err.log`
- Review this README for common troubleshooting steps
- Verify API key configuration and budget status
