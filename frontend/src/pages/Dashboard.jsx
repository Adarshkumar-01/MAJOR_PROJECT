import { useEffect } from "react"

import { motion } from "framer-motion"

import GlassCard from "../components/common/GlassCard"

import ConceptGrid from "../components/dashboard/ConceptGrid"

import useDashboardStore from "../store/dashboardStore"

import {

  getProgress,

  getUnlockStatus

} from "../api/adaptiveApi"

function Dashboard() {

  const {

    progress,

    unlockStatus,

    setProgress,

    setUnlockStatus

  } = useDashboardStore()

  useEffect(() => {

    const fetchDashboard = async () => {

      try {

        const progressData =
          await getProgress()

        const unlockData =
          await getUnlockStatus()

        setProgress(
          progressData.progress
        )

        setUnlockStatus(
          unlockData
        )

      } catch (err) {

        console.error(err)
      }
    }

    fetchDashboard()

  }, [])

  const recommendedConcept =
    unlockStatus.find(
      (c) => !c.locked
    )

  return (

    <div className="space-y-8">

      {/* Welcome */}

      <motion.div

        initial={{ opacity: 0, y: 30 }}

        animate={{ opacity: 1, y: 0 }}

        transition={{ duration: 0.5 }}
      >

        <h1 className="text-5xl font-bold">

          Welcome Back 👋
        </h1>

        <p className="text-gray-400 mt-3 text-lg">

          Continue your adaptive learning journey
        </p>
      </motion.div>

      {/* Stats */}

      <div className="grid grid-cols-1 md:grid-cols-2 xl:grid-cols-3 gap-6">

        <GlassCard className="glow-hover">

          <h2 className="text-xl font-semibold mb-4">

            Concepts
          </h2>

          <div className="text-5xl font-bold text-cyan-400">

            {progress.length}
          </div>

        </GlassCard>

        <GlassCard className="glow-hover">

          <h2 className="text-xl font-semibold mb-4">

            Completed
          </h2>

          <div className="text-5xl font-bold text-green-400">

            {
              progress.filter(
                (p) =>
                  p.status === "Completed"
              ).length
            }
          </div>

        </GlassCard>

        <GlassCard className="glow-hover">

          <h2 className="text-xl font-semibold mb-4">

            Avg Mastery
          </h2>

          <div className="text-5xl font-bold text-purple-400">

            {

              progress.length > 0

                ? Math.round(

                    progress.reduce(
                      (acc, p) =>
                        acc + p.mastery_score,
                      0
                    ) / progress.length
                  )

                : 0

            }%
          </div>

        </GlassCard>

      </div>

      {/* Recommendation */}

      {recommendedConcept && (

        <GlassCard className="glow-hover">

          <div className="flex items-center justify-between">

            <div>

              <h2 className="text-2xl font-bold">

                Recommended Next Concept
              </h2>

              <p className="text-gray-400 mt-2">

                {recommendedConcept.topic}
              </p>

            </div>

            <a

              href={`/learn/${recommendedConcept.concept_id}`}

              className="px-6 py-3 rounded-xl bg-gradient-to-r from-purple-600 to-cyan-500 font-semibold hover:opacity-90 transition-all"
            >

              Continue Learning
            </a>

          </div>

        </GlassCard>
      )}

      {/* Progression Grid */}

      <div>

        <h2 className="text-3xl font-bold mb-6">

          Concept Progression
        </h2>

        <ConceptGrid
          concepts={unlockStatus}
        />

      </div>

    </div>
  )
}

export default Dashboard