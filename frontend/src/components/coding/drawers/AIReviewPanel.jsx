import GlassCard from "../../common/GlassCard"

function AIReviewPanel({
    review,
    generating,
    onGenerate
}) {

    return (

        <GlassCard>

            <h3 className="text-2xl font-bold mb-5">
                AI Code Review
            </h3>

            {!review && !generating && (

                <div>

                    <p className="text-gray-400 mb-4">
                        No AI review generated yet.
                    </p>

                    <button
                        onClick={onGenerate}
                        className="px-4 py-2 rounded-lg bg-blue-600 hover:bg-blue-700 transition"
                    >
                        Generate AI Review
                    </button>

                </div>
            )}

            {generating && (

                <div className="text-gray-400">

                    <p>
                        🤖 Generating AI Review...
                    </p>

                    <p className="text-sm mt-2">
                        Please wait while the AI analyzes your code.
                    </p>

                </div>
            )}

            {review && !generating && (

                <div className="text-gray-300 whitespace-pre-line leading-8">

                    {review}

                </div>
            )}

        </GlassCard>
    )
}

export default AIReviewPanel