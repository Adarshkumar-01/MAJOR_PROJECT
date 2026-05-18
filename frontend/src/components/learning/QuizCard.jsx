import { useState } from "react"

import GlassCard from "../common/GlassCard"

function QuizCard({

  quiz,

  index
}) {

  const [selected, setSelected] =
    useState(null)

  const [showAnswer, setShowAnswer] =
    useState(false)

  const isCorrect =
    selected === quiz.answer

  return (

    <GlassCard>

      <h3 className="text-xl font-semibold mb-5">

        Q{index + 1}.
        {" "}
        {quiz.question}
      </h3>

      <div className="space-y-3">

        {quiz.options.map((option) => (

          <button

            key={option}

            onClick={() => {

              setSelected(option)

              setShowAnswer(true)
            }}

            className={`w-full text-left px-5 py-4 rounded-xl border transition-all

            ${

              showAnswer && option === quiz.answer

                ? "bg-green-500/20 border-green-500"

                : ""

            }

            ${

              showAnswer &&
              selected === option &&
              option !== quiz.answer

                ? "bg-red-500/20 border-red-500"

                : "border-white/10 hover:bg-white/5"
            }`}
          >

            {option}

          </button>
        ))}
      </div>

      {

        showAnswer && (

          <div className="mt-5 text-sm">

            {

              isCorrect

                ? (

                  <span className="text-green-400">

                    Correct Answer ✅
                  </span>
                )

                : (

                  <span className="text-red-400">

                    Wrong Answer ❌
                  </span>
                )
            }

          </div>
        )
      }

    </GlassCard>
  )
}

export default QuizCard