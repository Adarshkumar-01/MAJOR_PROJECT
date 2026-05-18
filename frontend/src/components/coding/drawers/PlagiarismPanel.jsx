import GlassCard from "../../common/GlassCard"

function PlagiarismPanel({

  plagiarism
}) {

  if (!plagiarism) {

    return (

      <div className="text-gray-400">

        No plagiarism data available.
      </div>
    )
  }

  return (

    <GlassCard>

      <h3 className="text-2xl font-bold mb-5">

        Plagiarism Analysis
      </h3>

      <div className="space-y-4">

        <div>

          <span className="font-semibold text-cyan-400">

            Similarity Score:
          </span>

          {" "}

          {
            plagiarism.similarity_score
            || 0
          }%
        </div>

        <div>

          <span className="font-semibold text-cyan-400">

            Verdict:
          </span>

          {" "}

          {
            plagiarism.verdict
            || "Original"
          }
        </div>

      </div>

    </GlassCard>
  )
}

export default PlagiarismPanel