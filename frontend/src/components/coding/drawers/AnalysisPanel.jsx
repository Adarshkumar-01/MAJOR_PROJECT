import GlassCard from "../../common/GlassCard"

function AnalysisPanel({

    analysis,

    generating,

    onGenerate

}) {

    if (!analysis && !generating) {

        return (

            <GlassCard>

                <h3 className="text-2xl font-bold mb-4">
                    Complexity Analysis
                </h3>

                <p className="text-gray-400 mb-4">
                    No analysis generated yet.
                </p>

                <button
                    type="button"
                    onClick={onGenerate}
                    className="px-4 py-2 rounded-lg bg-blue-600 hover:bg-blue-700 transition"
                >
                    Generate Analysis
                </button>

            </GlassCard>
        )
    }

    if (generating) {

        return (

            <GlassCard>

                <h3 className="text-2xl font-bold mb-4">
                    Complexity Analysis
                </h3>

                <p className="text-gray-400">
                    🤖 Generating analysis...
                </p>

                <p className="text-sm text-gray-500 mt-2">
                    Please wait while your code is being analyzed.
                </p>

            </GlassCard>
        )
    }

    return (

        <div className="space-y-5">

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

                        {analysis?.time_complexity || "Unknown"}

                    </div>

                    <div>

                        <span className="font-semibold text-cyan-400">
                            Algorithm:
                        </span>

                        {" "}

                        {analysis?.algorithm || "Unknown"}

                    </div>

                </div>

            </GlassCard>

        </div>
    )
}

export default AnalysisPanel