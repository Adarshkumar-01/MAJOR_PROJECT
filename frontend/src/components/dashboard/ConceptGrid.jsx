import { Link } from "react-router-dom"

import GlassCard from "../common/GlassCard"

function ConceptGrid({ concepts }) {

  return (

    <div className="grid grid-cols-1 md:grid-cols-2 xl:grid-cols-3 gap-5">

      {concepts.map((concept) => (

        <GlassCard
          key={concept.concept_id}
          className={`transition-all

          ${concept.locked

            ? "opacity-40"

            : "glow-hover"
          }`}
        >

          <div className="flex items-center justify-between">

            <div>

              <h3 className="text-xl font-semibold">

                {concept.topic}
              </h3>

              <p className="text-gray-400 mt-2">

                Mastery:
                {" "}
                {concept.mastery_score}%
              </p>

            </div>

            <div>

              {concept.locked
                ? "🔒"
                : "🔓"}
            </div>

          </div>

          {!concept.locked && (

            <Link

              to={`/learn/${concept.concept_id}`}

              className="mt-5 inline-block px-5 py-2 rounded-xl bg-gradient-to-r from-purple-600 to-cyan-500 hover:opacity-90 transition-all"
            >

              Continue
            </Link>
          )}

        </GlassCard>
      ))}
    </div>
  )
}

export default ConceptGrid