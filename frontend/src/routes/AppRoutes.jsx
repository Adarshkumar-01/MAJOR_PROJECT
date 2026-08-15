import { Routes, Route } from "react-router-dom"

import Login from "../pages/Login"
import Register from "../pages/Register"

import Dashboard from "../pages/Dashboard"
import Learn from "../pages/Learn"
import Practice from "../pages/Practice"
import Profile from "../pages/Profile"

import NotFound from "../pages/NotFound"

import ProtectedRoute from "./ProtectedRoute"

import AuthLayout from "../layouts/AuthLayout"
import AppLayout from "../layouts/AppLayout"
import PracticeLayout from "../layouts/PracticeLayout"

function AppRoutes() {

  return (

    <Routes>

      {/* Auth Routes */}

      <Route
        path="/login"
        element={
          <AuthLayout>
            <Login />
          </AuthLayout>
        }
      />

      <Route
        path="/register"
        element={
          <AuthLayout>
            <Register />
          </AuthLayout>
        }
      />

      {/* Protected App Routes */}

      <Route
        path="/dashboard"
        element={
          <ProtectedRoute>

            <AppLayout>
              <Dashboard />
            </AppLayout>

          </ProtectedRoute>
        }
      />

      <Route
        path="/learn/:conceptId"
        element={
          <ProtectedRoute>

            <AppLayout>
              <Learn />
            </AppLayout>

          </ProtectedRoute>
        }
      />

      <Route
        path="/profile"
        element={
          <ProtectedRoute>

            <AppLayout>
              <Profile />
            </AppLayout>

          </ProtectedRoute>
        }
      />

      {/* Practice Layout */}

      <Route
        path="/practice/:conceptId"
        element={
          <ProtectedRoute>

            <PracticeLayout>
              <Practice />
            </PracticeLayout>

          </ProtectedRoute>
        }
      />

      {/* Fallback */}

      <Route
        path="*"
        element={<NotFound />}
      />

    </Routes>
  )
}

export default AppRoutes