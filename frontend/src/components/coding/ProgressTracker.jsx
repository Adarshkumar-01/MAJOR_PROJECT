function ProgressTracker({

  progress
}) {

  if (!progress) return null

  const completed =

    progress.easy
    + progress.medium
    + progress.hard

  const percentage =

    Math.min(
      (completed / 3) * 100,
      100
    )

  return (

    <div className="glass-card p-6 space-y-5">

      <h2 className="text-2xl font-bold">

        Practice Progress

      </h2>

      {/* Progress Bar */}

      <div className="w-full h-4 bg-white/10 rounded-full overflow-hidden">

        <div

          className="h-full bg-cyan-400"

          style={{
            width: `${percentage}%`
          }}
        />

      </div>

      <p className="text-cyan-300">

        {percentage}% Concept Mastered

      </p>

      {/* Difficulty Progress */}

      <div className="space-y-3">

        <p>

          Easy:
          {" "}
          {progress.easy}
          {" / 1"}

        </p>

        <p>

          Medium:
          {" "}
          {progress.medium}
          {" / 1"}

        </p>

        <p>

          Hard:
          {" "}
          {progress.hard}
          {" / 1"}

        </p>

      </div>

    </div>
  )
}

export default ProgressTracker