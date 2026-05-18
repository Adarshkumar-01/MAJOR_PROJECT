import GlassCard from "../../common/GlassCard"

function AnalysisPanel({

  analysis,

  optimization
}) {

  if (!analysis) {

    return (

      <div className="text-gray-400">

        No analysis available.
      </div>
    )
  }

  return (

    <div className="space-y-5">

      {/* Complexity */}

      <GlassCard>

        <h3 className="text-2xl font-bold mb-4">

          Complexity Analysis
        </h3>

        <div className="space-y-3 text-gray-300">

          <div>

            <span className="font-semibold text-cyan-400">

              Time Complexity:
            </span>

            {" "}

            {
              analysis.time_complexity
              || "Unknown"
            }

          </div>

          <div>

            <span className="font-semibold text-cyan-400">

              Algorithm:
            </span>

            {" "}

            {
              analysis.algorithm
              || "Unknown"
            }

          </div>

        </div>

      </GlassCard>

      {/* Optimization */}

      {

        optimization && (

          <GlassCard>

            <h3 className="text-2xl font-bold mb-4">

              Optimization Suggestions
            </h3>

            <div className="text-gray-300 whitespace-pre-line leading-7">

              {

                optimization.suggestions
                || "No suggestions available."
              }

            </div>

          </GlassCard>
        )
      }

    </div>
  )
}

export default AnalysisPanel