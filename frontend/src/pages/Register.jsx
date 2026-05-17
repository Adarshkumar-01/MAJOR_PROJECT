import { useState } from "react"

import { useNavigate, Link } from "react-router-dom"

import { motion } from "framer-motion"

import { UserPlus } from "lucide-react"

import { registerUser } from "../api/authApi"

function Register() {

  const navigate = useNavigate()

  const [formData, setFormData] = useState({

    name: "",

    email: "",

    password: "",
  })

  const [loading, setLoading] = useState(false)

  const [error, setError] = useState("")

  const handleChange = (e) => {

    setFormData({

      ...formData,

      [e.target.name]: e.target.value,
    })
  }

  const handleSubmit = async (e) => {

    e.preventDefault()

    setLoading(true)

    setError("")

    try {

      await registerUser(formData)

      navigate("/login")

    } catch (err) {

      setError(

        err.response?.data?.detail
        || "Registration failed"
      )

    } finally {

      setLoading(false)
    }
  }

  return (

    <div className="relative w-full min-h-screen flex items-center justify-center overflow-hidden">

      {/* Background */}

      <div className="absolute inset-0">

        <div className="absolute top-[-100px] left-[-100px] w-[350px] h-[350px] bg-purple-600 opacity-30 blur-3xl rounded-full animate-pulse" />

        <div className="absolute bottom-[-120px] right-[-120px] w-[400px] h-[400px] bg-cyan-500 opacity-20 blur-3xl rounded-full animate-pulse" />

      </div>

      {/* Card */}

      <motion.div

        initial={{ opacity: 0, y: 40 }}

        animate={{ opacity: 1, y: 0 }}

        transition={{ duration: 0.7 }}

        className="glass-card glow-hover w-full max-w-md p-10 relative z-10"
      >

        {/* Header */}

        <div className="flex flex-col items-center mb-8">

          <div className="p-4 rounded-full bg-cyan-500/20 mb-4">

            <UserPlus size={32} />

          </div>

          <h1 className="text-3xl font-bold">

            Create Account
          </h1>

          <p className="text-gray-300 mt-2">

            Begin your adaptive journey
          </p>
        </div>

        {/* Error */}

        {error && (

          <div className="mb-4 bg-red-500/20 border border-red-500/30 rounded-lg p-3 text-sm text-red-300">

            {error}
          </div>
        )}

        {/* Form */}

        <form
          onSubmit={handleSubmit}
          className="space-y-5"
        >

          <div>

            <label className="block mb-2 text-sm text-gray-300">

              Name
            </label>

            <input

              type="text"

              name="name"

              value={formData.name}

              onChange={handleChange}

              required

              className="w-full px-4 py-3 rounded-xl bg-white/10 border border-white/10 outline-none focus:border-purple-500 transition-all"
            />
          </div>

          <div>

            <label className="block mb-2 text-sm text-gray-300">

              Email
            </label>

            <input

              type="email"

              name="email"

              value={formData.email}

              onChange={handleChange}

              required

              className="w-full px-4 py-3 rounded-xl bg-white/10 border border-white/10 outline-none focus:border-cyan-400 transition-all"
            />
          </div>

          <div>

            <label className="block mb-2 text-sm text-gray-300">

              Password
            </label>

            <input

              type="password"

              name="password"

              value={formData.password}

              onChange={handleChange}

              required

              minLength={8}

              className="w-full px-4 py-3 rounded-xl bg-white/10 border border-white/10 outline-none focus:border-purple-500 transition-all"
            />
          </div>
          <p className="text-xs text-gray-400 mt-2">

                    Password must be at least 8 characters
            </p>

          <button

            type="submit"

            disabled={loading}

            className="w-full py-3 rounded-xl bg-gradient-to-r from-cyan-500 to-purple-600 font-semibold hover:opacity-90 transition-all"
          >

            {loading
              ? "Creating Account..."
              : "Register"}
          </button>
        </form>

        {/* Footer */}

        <p className="mt-6 text-center text-gray-400 text-sm">

          Already have an account?{" "}

          <Link
            to="/login"
            className="text-cyan-400 hover:underline"
          >
            Login
          </Link>
        </p>

      </motion.div>
    </div>
  )
}

export default Register