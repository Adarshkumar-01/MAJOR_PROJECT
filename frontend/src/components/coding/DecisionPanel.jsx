import { useNavigate }
from "react-router-dom"

function DecisionPanel({

  decision,

  conceptId,

  currentDifficulty,

  onNextDifficulty,

  onNewProblem,

  onRetry,

  isSuccess,

})

{

  const navigate = useNavigate()

  if (!decision) return null
const isCorrect = isSuccess

const isCompleted =

  decision?.recommended_action
  === "concept_mastered"
const nextConceptId =Number(conceptId) + 1

  return (

    <div className="glass-card p-6 space-y-6">

      {/* AI Recommendation */}

      <div>

        <h3 className="text-2xl font-bold mb-3">

          AI Recommendation
        </h3>

        <p className="text-gray-300 leading-7">

          {

            decision?.message
            || "Continue practicing."
          }
          {
  isCompleted && (

    <p className="text-green-400 mt-4">

      🎉 You completed this concept
      successfully.

    </p>
  )
}

        </p>

      </div>

      {/* User Actions */}

      <div className="flex flex-wrap gap-4">

        {/* Retry */}

   {
  !isCorrect && (

    <button

      onClick={onRetry}

      className="px-5 py-3 rounded-xl bg-yellow-500/20 border border-yellow-400/30"
    >

      Retry Problem

    </button>

  )
}

        {/* Next Problem */}

       {
  isCorrect && !isCompleted && (

    <button

      onClick={onNextDifficulty}
      

      className="px-5 py-3 rounded-xl bg-cyan-500/20 border border-cyan-400/30"
    >

      Next Difficulty

    </button>

  )
}
    {
  isCorrect && !isCompleted && (

    <button

     onClick={onNewProblem}
      

      className="px-5 py-3 rounded-xl bg-blue-500/20 border border-blue-400/30"
    >

      New Problem
    </button>
  )
}
        {/* Revise Theory */}

        <button

          onClick={() =>
           navigate(`/learn/${conceptId}?level=${currentDifficulty}`
)
          }

          className="px-5 py-3 rounded-xl bg-purple-500/20 border border-purple-400/30"
        >

          Revise Theory
        </button>

        {/* Back to Learn */}

        <button

          onClick={() =>
           navigate(`/learn/${conceptId}`)
          }

          className="px-5 py-3 rounded-xl bg-white/10 border border-white/10"
        >

          Back to Learn
        </button>
        {
  isCompleted && (

    <button

      onClick={() =>
       navigate(

  `/learn/${nextConceptId}`
)
      }

      className="px-5 py-3 rounded-xl bg-green-500/20 border border-green-400/30"
    >

      Next Concept
    </button>
  )
}
{
  isCompleted && (

    <button

      onClick={onNewProblem}

      className="px-5 py-3 rounded-xl bg-cyan-500/20 border border-cyan-400/30"
    >

      Practice Again
    </button>
  )
}

      </div>

    </div>
  )
}

export default DecisionPanel