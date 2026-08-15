import { useEffect } from "react"

import { useParams, Link } from "react-router-dom"

import { motion } from "framer-motion"

import GlassCard from "../components/common/GlassCard"

import LearnSection from "../components/learning/LearnSection"

import QuizCard from "../components/learning/QuizCard"

import useConceptStore from "../store/conceptStore"

import { getConceptById }
from "../api/conceptApi"

import { useSearchParams }
from "react-router-dom"

function Learn() {

  const { conceptId } = useParams()
  const [searchParams] =
  useSearchParams()

  const level =
  searchParams.get("level")
  || "easy"

  const {

    concept,

    loading,

    setConcept,

    setLoading

  } = useConceptStore()

  useEffect(() => {

    const fetchConcept = async () => {

      try {

        setLoading(true)

        const data =
          await getConceptById(
            conceptId
          )

        setConcept(data)

      } catch (err) {

        console.error(err)

      } finally {

        setLoading(false)
      }
    }

    fetchConcept()

  }, [conceptId])

  if (loading) {

    return (

      <div className="text-white text-2xl">

        Loading concept...
      </div>
    )
  }

  if (!concept) {

    return (

      <div className="text-red-400 text-2xl">

        Concept not found
      </div>
    )
  }

  let quizzes = []

  try {

    quizzes =
      JSON.parse(
        concept.quiz_questions || "[]"
      )

  } catch {

    quizzes = []
  }
  const adaptiveTips = {

  easy: {

    title:
      "Beginner Guidance",

    content:
      "Focus on understanding the basic idea slowly. Don't worry about optimization yet."
  },

  medium: {

    title:
      "Practical Understanding",

    content:
      "Focus on applying the concept in real coding scenarios and problem solving."
  },

  hard: {

    title:
      "Advanced Insight",

    content:
      "Focus on edge cases, optimization, memory behavior, and interview-level understanding."
  }
}

  return (

    <div className="space-y-8">

      {/* Hero */}

      <motion.div

        initial={{ opacity: 0, y: 30 }}

        animate={{ opacity: 1, y: 0 }}

        transition={{ duration: 0.5 }}
      >

        <h1 className="text-5xl font-bold">

          {concept.topic}
        </h1>

        <p className="text-gray-400 mt-3 text-lg">

          Learn Java programming concepts
          step by step.
        </p>
        <p className="text-cyan-400 text-sm mt-2">

              Adaptive Level:{" "}{level}
      </p>

      </motion.div>

      {/* Detailed Explanation */}

      <LearnSection title="Detailed Explanation">

        {concept.detailed_explanation}

      </LearnSection>

      {/* Syntax */}

      <LearnSection title="Syntax Explanation">

        {concept.syntax_explanation}

      </LearnSection>

      {/* Theory Examples */}

      <LearnSection title="Theory Examples">

        {concept.theory_examples}

      </LearnSection>

      {/* Key Points */}

      <LearnSection title="Key Points">

        {concept.key_points}

      </LearnSection>

      {/* Common Mistakes */}

      <LearnSection title="Common Mistakes">

        {concept.common_mistakes}

      </LearnSection>
      {/* Adaptive Learning Guidance */}

<GlassCard className="space-y-4">

  <h2 className="text-3xl font-bold text-cyan-400">

    {
      adaptiveTips[level]?.title
    }

  </h2>

  <p className="text-gray-300 leading-8 text-lg">

    {
      adaptiveTips[level]?.content
    }

  </p>

</GlassCard>

      {/* Quiz */}

      {

        quizzes.length > 0 && (

          <div className="space-y-5">

            <h2 className="text-4xl font-bold">

              Quick Quiz
            </h2>

            {

              quizzes.map(

                (quiz, index) => (

                  <QuizCard

                    key={index}

                    quiz={quiz}

                    index={index}
                  />
                )
              )
            }

          </div>
        )
      }

      {/* CTA */}

      <GlassCard className="glow-hover">

        <div className="flex items-center justify-between">

          <div>

            <h2 className="text-2xl font-bold">

              Ready to Practice?
            </h2>

            <p className="text-gray-400 mt-2">

              Solve adaptive coding problems
              based on this concept.
            </p>

          </div>

          <Link

            to={`/practice/${concept.id}`}

            className="px-6 py-3 rounded-xl bg-gradient-to-r from-purple-600 to-cyan-500 font-semibold hover:opacity-90 transition-all"
          >

            Start Coding
          </Link>

        </div>

      </GlassCard>

    </div>
  )
}

export default Learn