import { Navigate } from "react-router-dom"

import useAuthStore from "../store/authStore"

function ProtectedRoute({

  children
}) {

  const {

    isAuthenticated,

    authLoading

  } = useAuthStore()

  if (authLoading) {

    return (

      <div className="min-h-screen flex items-center justify-center text-white text-2xl">

        Restoring session...
      </div>
    )
  }

  if (!isAuthenticated) {

    return <Navigate to="/login" />
  }

  return children
}

export default ProtectedRoute