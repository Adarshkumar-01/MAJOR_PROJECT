import { useEffect } from "react"

import { useParams, Link } from "react-router-dom"

import { motion } from "framer-motion"

import GlassCard from "../components/common/GlassCard"

import CodeBlock from "../components/learning/CodeBlock"

import useConceptStore from "../store/conceptStore"

import { getConceptById }
from "../api/conceptApi"

function Learn() {

  const { conceptId } = useParams()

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

  return (

    <div className="space-y-8">

      {/* Header */}

      <motion.div

        initial={{ opacity: 0, y: 30 }}

        animate={{ opacity: 1, y: 0 }}

        transition={{ duration: 0.5 }}
      >

        <h1 className="text-5xl font-bold">

          {concept.topic}
        </h1>

        <p className="text-gray-400 mt-3 text-lg">

          Difficulty:
          {" "}
          {concept.difficulty}
        </p>

      </motion.div>

      {/* Explanation */}

      <GlassCard>

        <h2 className="text-2xl font-bold mb-5">

          Concept Explanation
        </h2>

        <p className="text-gray-300 leading-8 whitespace-pre-line">

          {concept.explanation}
        </p>

      </GlassCard>

      {/* Example */}

      <GlassCard>

        <h2 className="text-2xl font-bold mb-5">

          Example Code
        </h2>

        <CodeBlock
          code={concept.example_code}
        />

      </GlassCard>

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

            Try Coding
          </Link>

        </div>

      </GlassCard>

    </div>
  )
}

export default Learn