import { useState } from "react"

import { useNavigate, Link } from "react-router-dom"

import { motion } from "framer-motion"

import { LogIn } from "lucide-react"

import { loginUser } from "../api/authApi"

import useAuthStore from "../store/authStore"

function Login() {

  const navigate = useNavigate()

  const login = useAuthStore(
    (state) => state.login
  )

  const [formData, setFormData] = useState({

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

      const data = await loginUser(formData)

      login(data.user)

      navigate("/dashboard")

    } catch (err) {

      setError(

        err.response?.data?.detail
        || "Login failed"
      )

    } finally {

      setLoading(false)
    }
  }

  return (

    <div className="relative w-full min-h-screen flex items-center justify-center overflow-hidden">

      {/* Animated Background */}

      <div className="absolute inset-0">

        <div className="absolute top-[-100px] left-[-100px] w-[350px] h-[350px] bg-purple-600 opacity-30 blur-3xl rounded-full animate-pulse" />

        <div className="absolute bottom-[-120px] right-[-120px] w-[400px] h-[400px] bg-cyan-500 opacity-20 blur-3xl rounded-full animate-pulse" />

      </div>

      {/* Login Card */}

      <motion.div

        initial={{ opacity: 0, y: 40 }}

        animate={{ opacity: 1, y: 0 }}

        transition={{ duration: 0.7 }}

        className="glass-card glow-hover w-full max-w-md p-10 relative z-10"
      >

        {/* Header */}

        <div className="flex flex-col items-center mb-8">

          <div className="p-4 rounded-full bg-purple-600/20 mb-4">

            <LogIn size={32} />

          </div>

          <h1 className="text-3xl font-bold">

            Welcome Back
          </h1>

          <p className="text-gray-300 mt-2">

            Continue your adaptive journey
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

              Email
            </label>

            <input

              type="email"

              name="email"

              value={formData.email}

              onChange={handleChange}

              required

              className="w-full px-4 py-3 rounded-xl bg-white/10 border border-white/10 outline-none focus:border-purple-500 transition-all"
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

              className="w-full px-4 py-3 rounded-xl bg-white/10 border border-white/10 outline-none focus:border-cyan-400 transition-all"
            />
          </div>

          <button

            type="submit"

            disabled={loading}

            className="w-full py-3 rounded-xl bg-gradient-to-r from-purple-600 to-cyan-500 font-semibold hover:opacity-90 transition-all"
          >

            {loading
              ? "Signing In..."
              : "Login"}
          </button>
        </form>

        {/* Footer */}

        <p className="mt-6 text-center text-gray-400 text-sm">

          Don’t have an account?{" "}

          <Link
            to="/register"
            className="text-cyan-400 hover:underline"
          >
            Register
          </Link>
        </p>

      </motion.div>
    </div>
  )
}

export default Login