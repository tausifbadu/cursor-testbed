import { BrowserRouter as Router, Routes, Route } from 'react-router-dom';
import AppLayout from './components/Layout/AppLayout';
import CustomersPage from './pages/CustomersPage';
import MetersPage from './pages/MetersPage';

function App() {
  return (
    <Router>
      <AppLayout>
        <Routes>
          <Route path="/" element={<CustomersPage />} />
          <Route path="/meters" element={<MetersPage />} />
        </Routes>
      </AppLayout>
    </Router>
  );
}

export default App;
