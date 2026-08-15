import { useEffect } from "react"

import AppRoutes from "./routes/AppRoutes"

import useAuthStore from "./store/authStore"

import { getCurrentUser }
from "./api/authApi"

function App() {

  const {

    restoreSession,

    setAuthLoading

  } = useAuthStore()

  useEffect(() => {

    const restoreAuth = async () => {

      try {

        const user =
          await getCurrentUser()

        restoreSession(user)

      } catch (err) {

        console.log(
          "No active session"
        )

        setAuthLoading(false)
      }
    }

    restoreAuth()

  }, [])

  return <AppRoutes />
}

export default App