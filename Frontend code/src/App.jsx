import { useState } from 'react'
import reactLogo from './assets/react.svg'
import viteLogo from '/vite.svg'
import './App.css'
import PurchaseOrderDashboard from './PurchaseOrderDashboard'

function App() {
  const [count, setCount] = useState(0)

  return (
    <>
     <PurchaseOrderDashboard/>
    </>
  )
}

export default App
