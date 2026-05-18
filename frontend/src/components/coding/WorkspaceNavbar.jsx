import { useNavigate }
from "react-router-dom"



function WorkspaceNavbar({

  autosaveStatus,

  onSubmit,

  submitting,

  conceptTitle,

  difficulty,

  conceptId
}){
  const navigate = useNavigate()
  console.log({

  conceptTitle,

  difficulty
})
  return (

    <div className="glass-card px-6 py-4 flex items-center justify-between">

      {/* Left */}


<div className="flex items-center gap-8">

  {/* Back Button */}

  <button

    onClick={() =>
      navigate(`/learn/${conceptId}`)
    }

    className="
      px-5 py-3
      rounded-2xl
      bg-white/5
      border border-white/10
      hover:bg-white/10
      transition-all
      text-sm
      font-medium
      backdrop-blur-xl
    "
  >

    ← Learn

  </button>

  {/* Concept Info */}

  <div>

    <h2 className="text-2xl font-bold text-white">

      {conceptTitle}

    </h2>

    <p className="text-cyan-400 text-sm mt-1">

      {difficulty} Difficulty

    </p>

  </div>

  {/* Workspace Label */}

  <div className="hidden md:block">

    <p className="text-gray-400 text-sm uppercase tracking-widest">

      Adaptive Coding Workspace

    </p>

  </div>

</div>

      {/* Right */}

      {/* Right */}

<div className="flex items-center gap-5">

  <div className="text-right">

    <p className="text-sm text-cyan-300">

      {autosaveStatus}

    </p>

    <p className="text-xs text-gray-500">

      Draft protected

    </p>

  </div>

  <button

    onClick={onSubmit}

    disabled={submitting}

    className="
      px-6 py-3
      rounded-2xl
      font-semibold
      bg-gradient-to-r
      from-cyan-500
      to-purple-500
      hover:scale-105
      transition-all
      shadow-lg shadow-cyan-500/20
    "
  >

    {
      submitting
      ? "Submitting..."
      : "Submit Code"
    }

  </button>

</div>
    </div>
  )
}

export default WorkspaceNavbar