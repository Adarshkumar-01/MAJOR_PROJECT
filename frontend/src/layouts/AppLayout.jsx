import Sidebar from "../components/common/Sidebar"

function AppLayout({ children }) {

  return (

    <div className="flex min-h-screen text-white">

      {/* Sidebar */}

      <Sidebar />

      {/* Main Content */}

      <main className="flex-1 p-8 overflow-y-auto">

        {children}

      </main>
    </div>
  )
}

export default AppLayout