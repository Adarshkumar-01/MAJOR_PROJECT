import GlassCard from "../common/GlassCard"

function ResultPanel({

  result
}) {

  if (!result) {

    return (

      <GlassCard>

        <h2 className="text-2xl font-bold mb-5">

          Output / Results
        </h2>

        <div className="text-gray-400">

          Submit code to view results.
        </div>

      </GlassCard>
    )
  }

  return (

    <GlassCard>

      <h2 className="text-2xl font-bold mb-6">

        Execution Result
      </h2>

      <div className="space-y-5">

        {/* Output */}

        <div>

          <h3 className="font-semibold mb-2">

            Output
          </h3>

          <pre className="bg-black/30 rounded-xl p-4 overflow-x-auto text-green-300">

{result.execution?.output || "No output"}
          </pre>

        </div>

        {/* Error */}

        {

          result.execution?.error && (

            <div>

              <h3 className="font-semibold mb-2 text-red-400">

                Error
              </h3>

              <pre className="bg-red-500/10 border border-red-500/20 rounded-xl p-4 overflow-x-auto text-red-300">

{result.execution.error}
              </pre>

            </div>
          )
        }

        {/* Metrics */}

        <div className="grid grid-cols-2 md:grid-cols-4 gap-4">

          <div className="bg-white/5 rounded-xl p-4">

            <div className="text-gray-400 text-sm">

              Mastery
            </div>

            <div className="text-2xl font-bold text-cyan-400">

              {
                result.learning
                  ?.mastery_score
              }%
            </div>

          </div>

          <div className="bg-white/5 rounded-xl p-4">

            <div className="text-gray-400 text-sm">

              Attempts
            </div>

            <div className="text-2xl font-bold text-purple-400">

              {
                result.learning
                  ?.attempts
              }
            </div>

          </div>

          <div className="bg-white/5 rounded-xl p-4">

            <div className="text-gray-400 text-sm">

              Execution
            </div>

            <div className="text-2xl font-bold text-green-400">

              {
                Math.round(
                  result.execution
                    ?.execution_time_ms || 0
                )
              }ms
            </div>

          </div>

          <div className="bg-white/5 rounded-xl p-4">

            <div className="text-gray-400 text-sm">

              Compile
            </div>

            <div className="text-2xl font-bold text-yellow-400">

              {
                Math.round(
                  result.execution
                    ?.compile_time_ms || 0
                )
              }ms
            </div>

          </div>

        </div>

        {/* Recommendation */}

        <div className="bg-cyan-500/10 border border-cyan-500/20 rounded-xl p-5">

          <h3 className="font-semibold mb-2 text-cyan-300">

            Recommendation
          </h3>

          <p className="text-gray-300">

            {
              result.learning
                ?.recommendation
            }
          </p>

        </div>

      </div>

    </GlassCard>
  )
}

export default ResultPanel