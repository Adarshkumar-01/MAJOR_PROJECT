import GlassCard from "../common/GlassCard"

function ProblemPanel({

  problem,

  loading
}) {

  if (loading) {

    return (

      <GlassCard className="h-full flex items-center justify-center">

        <div className="text-gray-400 text-lg">

          Loading adaptive problem...
        </div>

      </GlassCard>
    )
  }
  if (problem?.completed) {

  return (

    <div className="glass-card p-8 space-y-5">

      <h2 className="text-3xl font-bold text-green-400">

        🎉 Concept Completed
      </h2>

      <p className="text-gray-300 leading-7">

        {problem.message}
      </p>

    </div>
  )
}

  if (problem?.error) {

    return (

      <GlassCard className="h-full flex flex-col items-center justify-center text-center px-6">

        <div className="text-red-400 text-lg font-semibold">

          {problem.error}
        </div>

        {problem.detail && (

          <div className="text-gray-400 text-sm mt-3">

            {problem.detail}
          </div>
        )}

        <div className="text-gray-500 text-xs mt-4">

          If this mentions AI generation, make sure Ollama is running
          and OLLAMA_URL / MODEL_NAME are set correctly in the backend .env file.
        </div>

      </GlassCard>
    )
  }

  if (!problem) {

    return (

      <GlassCard className="h-full flex items-center justify-center">

        <div className="text-red-400 text-lg">

          No problem available
        </div>

      </GlassCard>
    )
  }

  return (

    <GlassCard className="h-full overflow-y-auto">

      {/* Title */}

      <div className="mb-6">

        <h2 className="text-2xl font-bold">

          {problem.title}
        </h2>

        <p className="text-sm text-cyan-400 mt-2">

          Difficulty:
          {" "}
          {problem.difficulty}
        </p>

      </div>

      {/* Description */}

      <div className="mb-6">

        <h3 className="font-semibold text-white mb-3">

          Problem Statement
        </h3>

        <p className="text-gray-300 whitespace-pre-line leading-7">

          {problem.description}
        </p>

      </div>

      {/* Expected Output */}

      <div className="mb-6">

        <h3 className="font-semibold text-white mb-3">

          Expected Output
        </h3>

        <pre className="bg-black/30 rounded-xl p-4 text-green-300 overflow-x-auto">

{problem.expected_output}
        </pre>

      </div>

      {/* Constraints */}

      <div>

        <h3 className="font-semibold text-white mb-3">

          Constraints
        </h3>

        <ul className="list-disc list-inside space-y-2 text-gray-300">

          {

            problem.constraints?.map(

              (item, index) => (

                <li key={index}>

                  {item}

                </li>
              )
            )
          }

        </ul>

      </div>

    </GlassCard>
  )
}

export default ProblemPanel