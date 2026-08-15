import GlassCard from "../../common/GlassCard"

function PlagiarismPanel({
    plagiarism,
    generating,
    onGenerate
}) {

    if (!plagiarism && !generating) {

        return (
            <GlassCard>

                <h3 className="text-2xl font-bold mb-5">
                    Plagiarism Analysis
                </h3>

                <p className="text-gray-400 mb-4">
                    No plagiarism analysis generated yet.
                </p>

                <button
                    type="button"
                    onClick={onGenerate}
                    className="px-4 py-2 rounded-lg bg-blue-600 hover:bg-blue-700 transition"
                >
                    Check Plagiarism
                </button>

            </GlassCard>
        )
    }

    if (generating) {

        return (
            <GlassCard>

                <h3 className="text-2xl font-bold mb-5">
                    Plagiarism Analysis
                </h3>

                <p className="text-gray-400">
                    🔍 Checking your code for similarity...
                </p>

                <p className="text-sm text-gray-500 mt-2">
                    Please wait while the analysis is completed.
                </p>

            </GlassCard>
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

                    {plagiarism.similarity_score || 0}%

                </div>

                <div>

                    <span className="font-semibold text-cyan-400">
                        Verdict:
                    </span>

                    {" "}

                    {plagiarism.verdict || "Original"}

                </div>

            </div>

        </GlassCard>
    )
}

export default PlagiarismPanel