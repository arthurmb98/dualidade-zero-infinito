import { Route, Routes } from 'react-router-dom'

import { Nav } from '@/components/Nav'
import { CasesPage } from '@/pages/CasesPage'
import { DualityPage } from '@/pages/DualityPage'
import { ExperimentsPage } from '@/pages/ExperimentsPage'
import { ReportPage } from '@/pages/ReportPage'
import { SimulationPage } from '@/pages/SimulationPage'

export default function App() {
  return (
    <>
      <Nav />
      <main>
        <Routes>
          <Route path="/" element={<DualityPage />} />
          <Route path="/simulacao" element={<SimulationPage />} />
          <Route path="/experimentos" element={<ExperimentsPage />} />
          <Route path="/casos" element={<CasesPage />} />
          <Route path="/parecer" element={<ReportPage />} />
        </Routes>
      </main>
    </>
  )
}
