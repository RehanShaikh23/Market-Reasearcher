import { BrowserRouter, Routes, Route } from 'react-router-dom';
import '@/App.css';
import Dashboard from '@/pages/Dashboard';
import NewResearch from '@/pages/NewResearch';
import ViewReport from '@/pages/ViewReport';
import { Toaster } from '@/components/ui/sonner';

function App() {
  return (
    <div className="App">
      <BrowserRouter>
        <Routes>
          <Route path="/" element={<Dashboard />} />
          <Route path="/new" element={<NewResearch />} />
          <Route path="/report/:id" element={<ViewReport />} />
        </Routes>
      </BrowserRouter>
      <Toaster />
    </div>
  );
}

export default App;