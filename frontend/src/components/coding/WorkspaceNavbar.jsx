function WorkspaceNavbar() {

  return (

    <div className="glass-card px-6 py-4 flex items-center justify-between">

      {/* Left */}

      <div>

        <h1 className="text-2xl font-bold">

          Adaptive Practice
        </h1>

        <p className="text-gray-400 text-sm mt-1">

          Java Programming Workspace
        </p>

      </div>

      {/* Right */}

      <div className="flex items-center gap-4">

        <div className="text-sm text-gray-400">

          Autosave Disabled
        </div>

        <button

          className="px-6 py-3 rounded-xl bg-gradient-to-r from-purple-600 to-cyan-500 font-semibold hover:opacity-90 transition-all"
        >

          Submit Code
        </button>

      </div>

    </div>
  )
}

export default WorkspaceNavbar