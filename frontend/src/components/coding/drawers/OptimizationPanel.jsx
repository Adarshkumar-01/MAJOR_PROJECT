import GlassCard from "../../common/GlassCard"

function OptimizationPanel({
    optimization,
    generating,
    onGenerate
}) {

    if (!optimization && !generating) {

        return (
            <GlassCard>

                <h3 className="text-2xl font-bold mb-4">
                    Optimization
                </h3>

                <p className="text-gray-400 mb-4">
                    No optimization generated yet.
                </p>

                <button
                    type="button"
                    onClick={onGenerate}
                    className="px-4 py-2 rounded-lg bg-blue-600 hover:bg-blue-700 transition"
                >
                    Generate Optimization
                </button>

            </GlassCard>
        )
    }

    if (generating) {

        return (
            <GlassCard>

                <h3 className="text-2xl font-bold mb-4">
                    Optimization
                </h3>

                <p className="text-gray-400">
                    🤖 Generating optimization suggestions...
                </p>

                <p className="text-sm text-gray-500 mt-2">
                    Please wait while your code is analyzed.
                </p>

            </GlassCard>
        )
    }

    let result = optimization

    // Handle JSON string if backend returns one
    if (typeof result === "string") {

        try {
            result = JSON.parse(result)
        } catch {
            result = {
                suggestions: result
            }
        }
    }

    return (
        <GlassCard>

            <h3 className="text-2xl font-bold mb-4">
                Optimization Suggestions
            </h3>

            <div className="space-y-4 text-gray-300">

                {result?.better_algorithm && (
                    <div>
                        <span className="font-semibold text-cyan-400">
                            Better Algorithm:
                        </span>

                        <p className="mt-1">
                            {result.better_algorithm}
                        </p>
                    </div>
                )}

                {result?.current_complexity && (
                    <div>
                        <span className="font-semibold text-cyan-400">
                            Current Complexity:
                        </span>

                        <p className="mt-1">
                            {result.current_complexity}
                        </p>
                    </div>
                )}

                {result?.improved_complexity && (
                    <div>
                        <span className="font-semibold text-cyan-400">
                            Improved Complexity:
                        </span>

                        <p className="mt-1">
                            {result.improved_complexity}
                        </p>
                    </div>
                )}

                {result?.suggestions && (
                    <div>
                        <span className="font-semibold text-cyan-400">
                            Suggestions:
                        </span>

                        <p className="mt-1 whitespace-pre-line">
                            {typeof result.suggestions === "string"
                                ? result.suggestions
                                : JSON.stringify(
                                    result.suggestions,
                                    null,
                                    2
                                )}
                        </p>
                    </div>
                )}

            </div>

        </GlassCard>
    )
}

export default OptimizationPanel