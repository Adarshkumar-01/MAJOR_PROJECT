import { useEffect, useState } from "react"

import { motion } from "framer-motion"

import GlassCard from "../components/common/GlassCard"

import useAuthStore from "../store/authStore"

import useDashboardStore from "../store/dashboardStore"

import { getProgress } from "../api/adaptiveApi"

import { getUserBadges } from "../api/badgeApi"

import { getMyBlockchainAchievements } from "../api/blockchainApi"

function Profile() {

  const { user } = useAuthStore()

  const { progress, setProgress } = useDashboardStore()

  const [badges, setBadges] = useState([])

  const [blockchainAchievements, setBlockchainAchievements] = useState([])

  const [loading, setLoading] = useState(true)

  const [error, setError] = useState(null)

  useEffect(() => {

    const fetchProfileData = async () => {

      try {

        setLoading(true)

        const [progressData, badgeData, blockchainData] = await Promise.all([
          getProgress(),
          getUserBadges(),
          getMyBlockchainAchievements(),
        ])

        setProgress(progressData.progress)

        setBadges(badgeData)

        setBlockchainAchievements(blockchainData)

        setError(null)

      } catch (err) {

        console.error(err)

        setError(
          "Couldn't load profile data. Please try again."
        )

      } finally {

        setLoading(false)
      }
    }

    fetchProfileData()

  }, [])

  const completedCount = progress.filter(
    (p) => p.status === "Completed"
  ).length

  const avgMastery =
    progress.length > 0
      ? Math.round(
          progress.reduce(
            (acc, p) => acc + p.mastery_score,
            0
          ) / progress.length
        )
      : 0

  const totalAttempts = progress.reduce(
    (acc, p) => acc + (p.attempts || 0),
    0
  )

  return (

    <div className="space-y-8">

      {/* Header */}

      <motion.div
        initial={{ opacity: 0, y: 30 }}
        animate={{ opacity: 1, y: 0 }}
        transition={{ duration: 0.5 }}
      >

        <h1 className="text-5xl font-bold">
          Profile
        </h1>

        <p className="text-gray-400 mt-3 text-lg">
          Your learning journey at a glance
        </p>

      </motion.div>

      {error && (

        <GlassCard>
          <p className="text-red-400">{error}</p>
        </GlassCard>
      )}

      {/* User Info */}

      <GlassCard className="glow-hover">

        <div className="flex items-center gap-6">

          <div className="w-20 h-20 rounded-full bg-gradient-to-r from-purple-600 to-cyan-500 flex items-center justify-center text-3xl font-bold">
            {user?.name
              ? user.name.charAt(0).toUpperCase()
              : "?"}
          </div>

          <div>

            <h2 className="text-2xl font-bold">
              {user?.name || "Loading..."}
            </h2>

            <p className="text-gray-400 mt-1">
              {user?.email || ""}
            </p>

          </div>

        </div>

      </GlassCard>

      {/* Stats */}

      <div className="grid grid-cols-1 md:grid-cols-2 xl:grid-cols-4 gap-6">

        <GlassCard className="glow-hover">
          <h2 className="text-xl font-semibold mb-4">
            Concepts
          </h2>
          <div className="text-5xl font-bold text-cyan-400">
            {loading ? "-" : progress.length}
          </div>
        </GlassCard>

        <GlassCard className="glow-hover">
          <h2 className="text-xl font-semibold mb-4">
            Completed
          </h2>
          <div className="text-5xl font-bold text-green-400">
            {loading ? "-" : completedCount}
          </div>
        </GlassCard>

        <GlassCard className="glow-hover">
          <h2 className="text-xl font-semibold mb-4">
            Avg Mastery
          </h2>
          <div className="text-5xl font-bold text-purple-400">
            {loading ? "-" : `${avgMastery}%`}
          </div>
        </GlassCard>

        <GlassCard className="glow-hover">
          <h2 className="text-xl font-semibold mb-4">
            Total Attempts
          </h2>
          <div className="text-5xl font-bold text-yellow-400">
            {loading ? "-" : totalAttempts}
          </div>
        </GlassCard>

      </div>

      {/* Badges */}

      <div>

        <h2 className="text-3xl font-bold mb-6">
          Badges
        </h2>

        {!loading && badges.length === 0 && (

          <GlassCard>
            <p className="text-gray-400">
              No badges earned yet. Keep learning to unlock some!
            </p>
          </GlassCard>
        )}

        {badges.length > 0 && (

          <div className="grid grid-cols-2 md:grid-cols-3 xl:grid-cols-4 gap-5">

            {badges.map((b, idx) => (

              <GlassCard
                key={idx}
                className="glow-hover text-center"
              >

                <div className="text-4xl mb-3">🏆</div>

                <p className="font-semibold">
                  {b.badge}
                </p>

              </GlassCard>
            ))}

          </div>
        )}

      </div>

      {/* Blockchain Achievements */}

      <div>

        <h2 className="text-3xl font-bold mb-6">
          Blockchain Achievements
        </h2>

        {!loading && blockchainAchievements.length === 0 && (

          <GlassCard>
            <p className="text-gray-400">
              No blockchain-verified achievements yet. Master a concept
              (70%+ mastery, all difficulties solved) to earn one.
            </p>
          </GlassCard>
        )}

        {blockchainAchievements.length > 0 && (

          <div className="space-y-4">

            {blockchainAchievements.map((a, idx) => {

              const concept = progress.find(
                (p) => p.id === a.concept_id
              )

              return (

                <GlassCard key={idx} className="glow-hover">

                  <div className="flex items-center justify-between flex-wrap gap-3">

                    <div>

                      <h3 className="text-lg font-semibold">
                        {concept?.topic || `Concept #${a.concept_id}`}
                      </h3>

                      <p className="text-gray-400 text-sm mt-1">
                        {a.achievement_type} · Mastery {a.mastery_score}%
                      </p>

                      {a.tx_hash && (

                        <p className="text-gray-500 text-xs mt-2 font-mono break-all">
                          Tx: {a.tx_hash}
                        </p>
                      )}

                    </div>

                    <span
                      className={
                        a.status === "verified"
                          ? "px-3 py-1 rounded-full text-xs font-semibold bg-green-500/20 text-green-400"
                          : a.status === "pending"
                          ? "px-3 py-1 rounded-full text-xs font-semibold bg-yellow-500/20 text-yellow-400"
                          : "px-3 py-1 rounded-full text-xs font-semibold bg-red-500/20 text-red-400"
                      }
                    >
                      {a.status === "verified"
                        ? "⛓ Blockchain Verified"
                        : a.status === "pending"
                        ? "Pending"
                        : "Failed"}
                    </span>

                  </div>

                </GlassCard>
              )
            })}

          </div>
        )}

      </div>

      {/* Concept Breakdown */}

      <div>

        <h2 className="text-3xl font-bold mb-6">
          Concept Mastery Breakdown
        </h2>

        {!loading && progress.length === 0 && (

          <GlassCard>
            <p className="text-gray-400">
              No progress yet. Start a concept from the dashboard to see it here.
            </p>
          </GlassCard>
        )}

        {progress.length > 0 && (

          <div className="space-y-4">

            {progress.map((p) => {

              const verified = blockchainAchievements.find(
                (a) => a.concept_id === p.id && a.status === "verified"
              )

              return (

                <GlassCard key={p.id}>

                  <div className="flex items-center justify-between">

                    <div>

                      <h3 className="text-lg font-semibold flex items-center gap-2">
                        {p.topic}

                        {verified && (

                          <span className="text-xs px-2 py-0.5 rounded-full bg-green-500/20 text-green-400">
                            ⛓ Verified
                          </span>
                        )}
                      </h3>

                      <p className="text-gray-400 text-sm mt-1">
                        {p.status} · {p.attempts} attempt
                        {p.attempts === 1 ? "" : "s"}
                      </p>

                    </div>

                    <div className="text-2xl font-bold text-cyan-400">
                      {p.mastery_score}%
                    </div>

                  </div>

                </GlassCard>
              )
            })}

          </div>
        )}

      </div>

    </div>
  )
}

export default Profile
