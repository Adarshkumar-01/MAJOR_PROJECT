import GlassCard from "../../common/GlassCard"

function AIReviewPanel({

  review
}) {

  return (

    <GlassCard>

      <h3 className="text-2xl font-bold mb-5">

        AI Code Review
      </h3>

      <div className="text-gray-300 whitespace-pre-line leading-8">

        {

          review
          || "No AI review available."
        }

      </div>

    </GlassCard>
  )
}

export default AIReviewPanel