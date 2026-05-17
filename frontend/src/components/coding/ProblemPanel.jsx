import GlassCard from "../common/GlassCard"

function ProblemPanel() {

  return (

    <GlassCard className="h-full">

      {/* Title */}

      <div className="mb-6">

        <h2 className="text-2xl font-bold">

          Two Sum Problem
        </h2>

        <p className="text-sm text-cyan-400 mt-2">

          Difficulty: Easy
        </p>

      </div>

      {/* Description */}

      <div className="space-y-5 text-gray-300 leading-7">

        <div>

          <h3 className="font-semibold text-white mb-2">

            Description
          </h3>

          <p>

            Given an array of integers and a target value,
            return indices of the two numbers such that they
            add up to the target.
          </p>

        </div>

        {/* Example */}

        <div>

          <h3 className="font-semibold text-white mb-2">

            Example
          </h3>

          <pre className="bg-black/30 rounded-xl p-4 text-sm overflow-x-auto">

Input:
nums = [2,7,11,15]
target = 9

Output:
[0,1]
          </pre>

        </div>

        {/* Constraints */}

        <div>

          <h3 className="font-semibold text-white mb-2">

            Constraints
          </h3>

          <ul className="list-disc list-inside space-y-2">

            <li>
              Array length ≥ 2
            </li>

            <li>
              Exactly one valid solution exists
            </li>

            <li>
              Time complexity target:
              O(n)
            </li>

          </ul>

        </div>

      </div>

    </GlassCard>
  )
}

export default ProblemPanel